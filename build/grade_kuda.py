"""Colour grade and cut out Kuda Magaya's portrait. No generative change to the person."""
from __future__ import annotations

import os
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from rembg import remove, new_session

HERE = os.path.dirname(os.path.abspath(__file__))
PHOTOS = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(HERE))),
    "1 Brand",
    "Photos",
)
STATIC_IMG = os.path.join(HERE, "static", "assets", "img")
ORIGINAL = os.path.join(PHOTOS, "Magaya Advisory | Kuda Magaya Portrait Original | v1.jpg")
GRADED = os.path.join(PHOTOS, "Magaya Advisory | Kuda Magaya Portrait Graded | v1.jpg")
CUTOUT = os.path.join(PHOTOS, "Magaya Advisory | Kuda Magaya Portrait Cutout | v1.png")
WEB = os.path.join(STATIC_IMG, "kuda-magaya-portrait.webp")
WEB_JPG = os.path.join(STATIC_IMG, "kuda-magaya-portrait.jpg")
DEBUG = "/tmp/kuda-photo"

# Clean cool grey with a faint emerald lean
BG_TOP = np.array([232, 236, 234], dtype=np.float32)
BG_BOT = np.array([222, 228, 226], dtype=np.float32)


def s_curve(x, amount=0.11):
    return np.clip((x - 0.5) * (1.0 + amount) + 0.5, 0.0, 1.0)


def grade_rgb(rgb: np.ndarray) -> np.ndarray:
    """Mild contrast, natural skin midtones, cool emerald-leaning shadows. No smoothing."""
    x = rgb.astype(np.float32) / 255.0
    x = s_curve(x, 0.11)

    y = 0.2126 * x[:, :, 0] + 0.7152 * x[:, :, 1] + 0.0722 * x[:, :, 2]

    # Shadows: slightly cooler and faintly emerald (down red, up green, tiny blue)
    shadow = np.clip(1.0 - y / 0.42, 0.0, 1.0)
    shadow = np.power(shadow, 1.25)[..., None]
    x = x + shadow * np.array([-0.018, 0.014, 0.010], dtype=np.float32)

    # Midtones: keep skin natural and a little alive, avoid a green cast on the face
    mid = np.exp(-((y - 0.46) ** 2) / (2 * 0.13 ** 2))[..., None]
    x = x + mid * np.array([0.014, 0.003, -0.010], dtype=np.float32)

    # Gentle lift so the grade does not go muddy
    x = np.clip(x * 1.025, 0.0, 1.0)
    return (x * 255.0 + 0.5).astype(np.uint8)


def unsharp(img: Image.Image, radius, percent, threshold) -> Image.Image:
    return img.filter(ImageFilter.UnsharpMask(radius=radius, percent=percent, threshold=threshold))


def refine_alpha(alpha: np.ndarray) -> np.ndarray:
    """Clean small holes and feather the edge slightly. Keep hair detail."""
    import cv2

    a = alpha.astype(np.uint8)
    # Close tiny holes inside the figure
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    opaque = (a > 200).astype(np.uint8) * 255
    opaque = cv2.morphologyEx(opaque, cv2.MORPH_CLOSE, kernel, iterations=1)
    a = np.maximum(a, opaque)

    # Light denoise on the matte, preserve fine edge strands
    a = cv2.medianBlur(a, 3)
    a = cv2.GaussianBlur(a, (0, 0), 0.6)
    return a


def defringe(rgb: np.ndarray, alpha: np.ndarray) -> np.ndarray:
    """Push edge colours inward so grey studio fringe does not sit on hair or shoulders."""
    import cv2

    a = alpha.astype(np.float32) / 255.0
    # Colour from more-opaque pixels
    core = (a > 0.85).astype(np.uint8) * 255
    rgb32 = rgb.astype(np.float32)
    out = rgb32.copy()
    # Dilate the core colours outward a few pixels
    core_rgb = rgb32 * (core[..., None] / 255.0)
    for _ in range(4):
        core = cv2.dilate(core, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))
        for c in range(3):
            ch = core_rgb[:, :, c]
            dil = cv2.dilate(ch, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))
            core_rgb[:, :, c] = np.where(ch > 0, ch, dil)
    edge = (a > 0.05) & (a < 0.92)
    # Mix edge pixels toward interior colour
    w = ((0.92 - a) / 0.92) * 0.85
    w = np.clip(w, 0, 1)[..., None]
    out = np.where(edge[..., None], rgb32 * (1 - w) + core_rgb * w, out)
    return np.clip(out, 0, 255).astype(np.uint8)


def even_background(h, w) -> np.ndarray:
    """Clean cool grey sweep, no marks, no left-edge falloff."""
    t = np.linspace(0, 1, h, dtype=np.float32)[:, None]
    col = BG_TOP[None, :] * (1 - t) + BG_BOT[None, :] * t
    bg = np.repeat(col[:, None, :], w, axis=1)
    # Very soft centre light behind the figure, still even
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    cx, cy = w * 0.52, h * 0.28
    r = np.sqrt(((xx - cx) / (w * 0.70)) ** 2 + ((yy - cy) / (h * 0.80)) ** 2)
    lift = np.clip(1.0 - r, 0, 1) ** 1.4 * 8.0  # up to +8 levels
    bg = np.clip(bg + lift[..., None], 0, 255)
    return bg.astype(np.uint8)


def make_cutout(rgb: np.ndarray, alpha: np.ndarray) -> Image.Image:
    a = refine_alpha(alpha)
    rgb = defringe(rgb, a)
    rgba = np.dstack([rgb, a])
    return Image.fromarray(rgba, "RGBA")


def circular_crop(graded: Image.Image, alpha: np.ndarray, size=600) -> Image.Image:
    """Face and shoulders, circular, from the graded portrait."""
    h, w = alpha.shape
    ys, xs = np.where(alpha > 80)
    if len(xs) == 0:
        box = (0, 0, w, h)
    else:
        x0, x1 = xs.min(), xs.max()
        y0, y1 = ys.min(), ys.max()
        # Head sits in the upper part of the silhouette. Centre on the face.
        face_y = y0 + int((y1 - y0) * 0.18)
        face_x = int(xs[ys < y0 + (y1 - y0) * 0.35].mean()) if np.any(ys < y0 + (y1 - y0) * 0.35) else (x0 + x1) // 2
        # Include shoulders: width a bit wider than the head
        side = int((y1 - y0) * 0.52)
        side = max(side, int((x1 - x0) * 0.95))
        cx, cy = face_x, face_y + int(side * 0.08)
        half = side // 2
        l = max(0, cx - half)
        t = max(0, cy - half)
        r = min(w, l + side)
        b = min(h, t + side)
        # Re-centre if we hit an edge
        if r - l < side:
            l = max(0, r - side)
        if b - t < side:
            t = max(0, b - side)
        box = (l, t, l + (r - l), t + (b - t))

    crop = graded.crop(box).convert("RGB")
    # Slight additional headroom: already computed. Resize to square then circle.
    crop = crop.resize((size, size), Image.Resampling.LANCZOS)
    crop = unsharp(crop, radius=1.0, percent=45, threshold=2)
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size - 1, size - 1), fill=255)
    # Soft 1px edge so the CSS circle does not alias twice
    mask = mask.filter(ImageFilter.GaussianBlur(0.6))
    out = Image.new("RGB", (size, size), (6, 46, 39))  # deep emerald behind any AA
    out.paste(crop, (0, 0))
    # Keep as a square image; the page CSS will clip to a circle.
    return crop


def main():
    os.makedirs(DEBUG, exist_ok=True)
    os.makedirs(STATIC_IMG, exist_ok=True)

    src = Image.open(ORIGINAL).convert("RGB")
    print("original", src.size)
    src.save(os.path.join(DEBUG, "original.jpg"), quality=95)

    print("segmenting...")
    session = new_session("u2net_human_seg")
    cut_raw = remove(
        src,
        session=session,
        alpha_matting=True,
        alpha_matting_foreground_threshold=230,
        alpha_matting_background_threshold=15,
        alpha_matting_erode_size=8,
    )
    if cut_raw.mode != "RGBA":
        cut_raw = cut_raw.convert("RGBA")
    cut_raw.save(os.path.join(DEBUG, "rembg-raw.png"))

    arr = np.array(cut_raw)
    rgb0, alpha0 = arr[:, :, :3], arr[:, :, 3]
    print("alpha range", int(alpha0.min()), int(alpha0.max()), "mean fg", float(alpha0[alpha0 > 10].mean()) if np.any(alpha0 > 10) else 0)

    # Grade the original RGB (full frame), then apply the matte
    graded_full = grade_rgb(np.array(src))
    graded_img = Image.fromarray(graded_full, "RGB")
    # Clarity (wide, gentle) then a light sharpen. No smoothing.
    graded_img = unsharp(graded_img, radius=14, percent=28, threshold=3)
    graded_img = unsharp(graded_img, radius=1.2, percent=55, threshold=2)
    graded_full = np.array(graded_img)

    cut = make_cutout(graded_full, alpha0)
    cut.save(CUTOUT, "PNG")
    print("wrote", CUTOUT, os.path.getsize(CUTOUT))

    # Graded studio portrait: even background, subject only from the matte
    h, w = graded_full.shape[:2]
    bg = even_background(h, w)
    rgba = np.array(cut)
    a = (rgba[:, :, 3].astype(np.float32) / 255.0)[..., None]
    comp = (rgba[:, :, :3].astype(np.float32) * a + bg.astype(np.float32) * (1.0 - a))
    graded_out = Image.fromarray(np.clip(comp, 0, 255).astype(np.uint8), "RGB")
    graded_out.save(GRADED, "JPEG", quality=95, subsampling=0, optimize=True)
    print("wrote", GRADED, os.path.getsize(GRADED), graded_out.size)

    # Web circular-ready square crop of face and shoulders
    web = circular_crop(graded_out, rgba[:, :, 3], size=600)
    web.save(WEB_JPG, "JPEG", quality=90, optimize=True)
    try:
        web.save(WEB, "WEBP", quality=88, method=6)
        print("wrote", WEB, os.path.getsize(WEB))
    except Exception as e:
        print("webp failed", e)
    print("wrote", WEB_JPG, os.path.getsize(WEB_JPG))
    web.save(os.path.join(DEBUG, "web-crop.jpg"), quality=92)


if __name__ == "__main__":
    main()
