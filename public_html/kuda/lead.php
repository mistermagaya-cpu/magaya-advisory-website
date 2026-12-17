<?php
/**
 * Magaya Advisory | Personal landing follow up form | v1
 *
 * Receives POST from /kuda/ or /bruce/, emails admin@magayaadvisory.co.zw,
 * and appends a row to private/leads.csv in this folder. This handler
 * writes private/.htaccess when that deny file is missing, and does not
 * store the row until the folder is denied. The site root .htaccess and
 * this folder's .htaccess also forbid private/ URLs. The pages are live
 * as previews pending a KEEP.
 *
 * One handler serves each personal page. A leftover kuda-v2 return value
 * is treated as kuda, the QR target.
 */
declare(strict_types=1);

const TO_EMAIL = 'admin@magayaadvisory.co.zw';
const FROM_EMAIL = 'admin@magayaadvisory.co.zw';
const CSV_PATH = __DIR__ . '/private/leads.csv';
const MAX_LEN = 400;
const MAX_INTEREST = 800;

const ALLOWED_RETURNS = [
    'kuda' => '/kuda/',
    'kuda-v2' => '/kuda/',
    'bruce' => '/bruce/',
];

const CONTACT_LABELS = [
    'kuda' => 'Kuda Magaya',
    'bruce' => 'Bruce Nigel Magaya',
];

function clean_line(string $s): string
{
    $s = trim($s);
    $s = str_replace(["\r", "\n", "\0"], ' ', $s);
    return $s;
}

function redirect(string $path): void
{
    header('Location: ' . $path, true, 303);
    exit;
}

function normalize_key(string $key): string
{
    return $key === 'kuda-v2' ? 'kuda' : $key;
}

function return_key(): string
{
    $value = normalize_key(clean_line((string) ($_POST['return'] ?? '')));
    if (isset(ALLOWED_RETURNS[$value]) && $value !== 'kuda-v2') {
        return $value;
    }
    $contact = normalize_key(clean_line((string) ($_POST['contact'] ?? '')));
    if (isset(ALLOWED_RETURNS[$contact]) && $contact !== 'kuda-v2') {
        return $contact;
    }
    $folder = normalize_key(basename(__DIR__));
    return isset(ALLOWED_RETURNS[$folder]) ? $folder : 'kuda';
}

function return_path(string $key): string
{
    return ALLOWED_RETURNS[$key];
}

function private_htaccess_rules(): string
{
    return <<<'HTACCESS'
# Magaya Advisory | Deny web access to the lead CSV log
<IfModule mod_authz_core.c>
  Require all denied
</IfModule>
<IfModule !mod_authz_core.c>
  Deny from all
</IfModule>
HTACCESS;
}

function private_htaccess_denies(string $rules): bool
{
    return strpos($rules, 'Require all denied') !== false
        || preg_match('/Deny\s+from\s+all/i', $rules) === 1;
}

function ensure_private_dir(string $dir): bool
{
    if (!is_dir($dir) && !@mkdir($dir, 0750, true) && !is_dir($dir)) {
        return false;
    }

    $htaccess = $dir . '/.htaccess';
    $rules = private_htaccess_rules();
    if (!is_file($htaccess) || !private_htaccess_denies((string) @file_get_contents($htaccess))) {
        if (@file_put_contents($htaccess, $rules . "\n", LOCK_EX) === false) {
            return false;
        }
        @chmod($htaccess, 0644);
    }

    $current = @file_get_contents($htaccess);
    return is_string($current) && private_htaccess_denies($current);
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    $folder = normalize_key(basename(__DIR__));
    redirect(ALLOWED_RETURNS[$folder] ?? '/kuda/');
}

$key = return_key();
$base = return_path($key);
$label = CONTACT_LABELS[$key];

// Honeypot: treat completed bots as a silent success so they leave.
if (!empty($_POST['website'])) {
    redirect($base . '?sent=1');
}

$name = clean_line((string) ($_POST['name'] ?? ''));
$email = clean_line((string) ($_POST['email'] ?? ''));
$phone = clean_line((string) ($_POST['phone'] ?? ''));
$company = clean_line((string) ($_POST['company'] ?? ''));
$interest = clean_line((string) ($_POST['interest'] ?? ''));
$event = clean_line((string) ($_POST['event'] ?? ''));
$utm = clean_line((string) ($_POST['utm_source'] ?? ''));
$contact = $key;

if ($name === '' || strlen($name) > MAX_LEN) {
    redirect($base . '?error=1');
}
if (!filter_var($email, FILTER_VALIDATE_EMAIL) || strlen($email) > MAX_LEN) {
    redirect($base . '?error=1');
}
if ($phone === '' || strlen($phone) > MAX_LEN) {
    redirect($base . '?error=1');
}
if (strlen($company) > MAX_LEN || strlen($interest) > MAX_INTEREST || strlen($event) > MAX_LEN) {
    redirect($base . '?error=1');
}

$when = (new DateTimeImmutable('now', new DateTimeZone('Africa/Harare')))->format('Y-m-d H:i:s');
$ip = clean_line((string) ($_SERVER['REMOTE_ADDR'] ?? ''));
$ua = clean_line(substr((string) ($_SERVER['HTTP_USER_AGENT'] ?? ''), 0, 250));

$dir = dirname(CSV_PATH);
if (!ensure_private_dir($dir)) {
    redirect($base . '?error=1');
}

$new = !file_exists(CSV_PATH);
$fh = fopen(CSV_PATH, 'ab');
if ($fh === false) {
    redirect($base . '?error=1');
}
if (!flock($fh, LOCK_EX)) {
    fclose($fh);
    redirect($base . '?error=1');
}
if ($new) {
    fputcsv($fh, [
        'submitted_at_harare',
        'contact',
        'name',
        'email',
        'phone',
        'company',
        'interest',
        'event_met_at',
        'utm_source',
        'ip',
        'user_agent',
    ]);
}
fputcsv($fh, [$when, $contact, $name, $email, $phone, $company, $interest, $event, $utm, $ip, $ua]);
flock($fh, LOCK_UN);
fclose($fh);

$subject = $label . ' follow up request from ' . $name;
$body = "A follow up meeting was requested from {$label}'s landing page.\n\n"
    . "Page: {$contact}\n"
    . "Submitted (Harare time): {$when}\n"
    . "Name: {$name}\n"
    . "Email: {$email}\n"
    . "Phone or WhatsApp: {$phone}\n"
    . "Company: {$company}\n"
    . "Interest: {$interest}\n"
    . "Event met at: {$event}\n"
    . "Campaign source: {$utm}\n"
    . "IP: {$ip}\n";

$headers = [
    'From: Magaya Advisory <' . FROM_EMAIL . '>',
    'Reply-To: ' . $email,
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=UTF-8',
    'X-Mailer: Magaya Advisory personal form',
];

// mail() may be disabled on some hosts. The CSV log is the backup record.
@mail(TO_EMAIL, '=?UTF-8?B?' . base64_encode($subject) . '?=', $body, implode("\r\n", $headers), '-f' . FROM_EMAIL);

redirect($base . '?sent=1');
