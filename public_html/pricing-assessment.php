<?php
/**
 * Magaya Advisory | Finance Pricing Assessment handler | v1 (preview only)
 *
 * Receives POST from the "Request a Pricing Assessment" form on the finance
 * rate card, validates the input, emails the submission and redirects back to
 * the page with a thank you state (?assessment=sent) or an error state
 * (?assessment=error). Mirrors the approach in bruce/lead.php and kuda/lead.php:
 * honeypot field, server side checks, mail() with a CSV backup log in a
 * private folder. This handler writes private/.htaccess when that deny file
 * is missing, and refuses to create the CSV until the folder is denied.
 * The site root .htaccess also forbids private/ URLs.
 *
 * The website never calculates or shows a price or quotation.
 */
declare(strict_types=1);

// Recipient of pricing assessment requests.
// OPEN POINT: kept as the existing admin@ mailbox for now, because
// finance@magayaadvisory.co.zw may not exist yet (mailboxes still being decided).
// Change this one constant when the finance mailbox is confirmed.
const ASSESSMENT_TO_EMAIL = 'admin@magayaadvisory.co.zw';
const ASSESSMENT_FROM_EMAIL = 'admin@magayaadvisory.co.zw';

const ASSESSMENT_CSV_PATH = __DIR__ . '/private/pricing-assessments.csv';
const MAX_LEN = 200;
const MAX_NOTES = 2000;

const ALLOWED_RETURNS = ['finance.html', 'accounting.html', 'finance-accounting.html'];

const BUSINESS_SIZES = ['Startup or sole proprietor', 'Small business', 'Growing SME', 'Established SME', 'Larger or multi entity organisation'];
const EMPLOYEES = ['None, owner only', '1 to 5', '6 to 20', '21 to 50', 'More than 50'];
const TRANSACTIONS = ['Fewer than 50', '50 to 150', '151 to 300', '301 to 600', 'More than 600', 'Not sure'];
const SERVICES = [
    'FINANCE ESSENTIALS', 'FINANCE & COMPLIANCE', 'OUTSOURCED FINANCE MANAGER', 'OUTSOURCED HEAD OF FINANCE',
    'Financial health check', 'Accounting records clean up', 'Annual budget preparation', 'Cash flow forecasting',
    'Financial modelling', 'Financial policies and procedures', 'Internal controls assessment',
    'Management reporting framework', 'Business feasibility assessment', 'Finance function review',
    'Onboarding',
];

function clean_line($v): string
{
    $s = is_string($v) ? trim($v) : '';
    return str_replace(["\r", "\n", "\0"], ' ', $s);
}

function clean_text($v): string
{
    $s = is_string($v) ? trim($v) : '';
    $s = str_replace(["\r\n", "\r", "\0"], "\n", $s);
    return $s;
}

function go(string $page, string $state): void
{
    header('Location: ' . $page . '?assessment=' . $state . '#pricing-assessment', true, 303);
    exit;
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

$return = clean_line($_POST['return'] ?? '');
$page = in_array($return, ALLOWED_RETURNS, true) ? $return : 'finance.html';

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    header('Location: ' . $page . '#pricing-assessment', true, 303);
    exit;
}

// Honeypot: bots that fill the hidden field get a silent thank you, nothing is stored or sent.
if (clean_line($_POST['website'] ?? '') !== '') {
    go($page, 'sent');
}

$name = clean_line($_POST['name'] ?? '');
$business = clean_line($_POST['business_name'] ?? '');
$email = clean_line($_POST['email'] ?? '');
$phone = clean_line($_POST['phone'] ?? '');
$size = clean_line($_POST['business_size'] ?? '');
$employees = clean_line($_POST['employees'] ?? '');
$transactions = clean_line($_POST['transactions'] ?? '');
$notes = clean_text($_POST['notes'] ?? '');
$consent = clean_line($_POST['consent'] ?? '');
$servicesIn = $_POST['services'] ?? [];
if (!is_array($servicesIn)) {
    $servicesIn = [];
}
$services = [];
foreach ($servicesIn as $s) {
    $s = clean_line($s);
    if (in_array($s, SERVICES, true) && !in_array($s, $services, true)) {
        $services[] = $s;
    }
}

$errors = [];
if ($name === '' || strlen($name) > MAX_LEN) { $errors[] = 'name'; }
if ($business === '' || strlen($business) > MAX_LEN) { $errors[] = 'business_name'; }
if (!filter_var($email, FILTER_VALIDATE_EMAIL) || strlen($email) > MAX_LEN) { $errors[] = 'email'; }
if ($phone === '' || strlen($phone) > MAX_LEN || !preg_match('/^[0-9 +()\-]{6,}$/', $phone)) { $errors[] = 'phone'; }
if (!in_array($size, BUSINESS_SIZES, true)) { $errors[] = 'business_size'; }
if (!in_array($employees, EMPLOYEES, true)) { $errors[] = 'employees'; }
if (!in_array($transactions, TRANSACTIONS, true)) { $errors[] = 'transactions'; }
if (count($services) === 0 || count($servicesIn) > count(SERVICES)) { $errors[] = 'services'; }
if (strlen($notes) > MAX_NOTES) { $errors[] = 'notes'; }
if ($consent !== 'yes') { $errors[] = 'consent'; }

if ($errors) {
    go($page, 'error');
}

$when = (new DateTimeImmutable('now', new DateTimeZone('Africa/Harare')))->format('Y-m-d H:i:s');
$serviceList = implode('; ', $services);

// CSV backup log (same approach as lead.php). Failure to log does not stop the email.
// Skip the CSV when private/.htaccess cannot be made to deny web access.
$logged = false;
$dir = dirname(ASSESSMENT_CSV_PATH);
if (ensure_private_dir($dir)) {
    $new = !file_exists(ASSESSMENT_CSV_PATH);
    $fh = @fopen(ASSESSMENT_CSV_PATH, 'ab');
    if ($fh !== false && flock($fh, LOCK_EX)) {
        if ($new) {
            fputcsv($fh, ['submitted_at_harare', 'name', 'business_name', 'email', 'phone', 'business_size',
                'employees', 'monthly_transactions', 'services', 'notes', 'consent', 'page']);
        }
        fputcsv($fh, [$when, $name, $business, $email, $phone, $size, $employees, $transactions, $serviceList, $notes, 'yes', $page]);
        flock($fh, LOCK_UN);
        $logged = true;
    }
    if ($fh !== false) {
        fclose($fh);
    }
}

$subject = 'Pricing assessment request from ' . $business;
$body = "A pricing assessment was requested from the finance rate card.\n\n"
    . "Submitted (Harare time): {$when}\n"
    . "Page: {$page}\n\n"
    . "Name: {$name}\n"
    . "Business name: {$business}\n"
    . "Email: {$email}\n"
    . "Phone or WhatsApp: {$phone}\n\n"
    . "Business size: {$size}\n"
    . "Number of employees: {$employees}\n"
    . "Monthly transaction volume: {$transactions}\n"
    . "Services required: {$serviceList}\n\n"
    . "Notes:\n" . ($notes !== '' ? $notes : '(none)') . "\n\n"
    . "Consent to use details to respond: yes\n"
    . "This request does not create a binding quotation.\n";

$headers = [
    'From: Magaya Advisory <' . ASSESSMENT_FROM_EMAIL . '>',
    'Reply-To: ' . $email,
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=UTF-8',
    'X-Mailer: Magaya Advisory pricing assessment form',
];

$sent = @mail(ASSESSMENT_TO_EMAIL, '=?UTF-8?B?' . base64_encode($subject) . '?=', $body, implode("\r\n", $headers), '-f' . ASSESSMENT_FROM_EMAIL);

// Thank you if the email went out or the backup log holds the request.
go($page, ($sent || $logged) ? 'sent' : 'error');
