#!/usr/bin/env python3

import random, base64, string, datetime, os, sys, hashlib

# ─── Flag & DNS Tunneling ──────────────────────────────────────────────────────
FLAG = "BlueRange{apt_hunt3r_thr34t_1nt3l}"

def split_flag_base32(flag: str, parts: int = 5) -> list:
    """Split flag into N parts and base32-encode each (no padding)."""
    chunk_size = len(flag) // parts
    chunks = []
    for i in range(parts):
        start = i * chunk_size
        end   = start + chunk_size if i < parts - 1 else len(flag)
        encoded = base64.b32encode(flag[start:end].encode()).decode().rstrip("=")
        chunks.append(encoded)
    return chunks

FLAG_PARTS = split_flag_base32(FLAG, 5)
print(f"[*] Flag parts (base32): {FLAG_PARTS}")

# ─── Configuration ─────────────────────────────────────────────────────────────
VICTIM_SERVER   = "webserver01.victim-corp.net"
APT_IP_WEB      = "45.142.212.100"   # Stage 1: web traversal
APT_IP_SSH      = "77.83.246.11"     # Stage 2: SSH login (different IP)
C2_DOMAIN       = "malicious-c2.com"
REDHERRING_IP   = "91.108.4.55"      # noisy SQLmap attacker

NORMAL_IPS = [
    "10.0.0." + str(i) for i in range(2, 20)
] + [
    "172.16.1." + str(i) for i in range(1, 15)
] + [
    "192.168.100." + str(i) for i in range(1, 30)
]

BOTS = ["203.0.113." + str(i) for i in [10,15,22,37,44,55,62,70,81,99]]

NORMAL_UA = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64; rv:109.0) Gecko/20100101 Firefox/115.0",
    "curl/7.88.1",
    "python-requests/2.31.0",
    "Go-http-client/1.1",
]

SQLMAP_UA = "sqlmap/1.7.12#stable (https://sqlmap.org)"

WEB_PATHS = [
    "/", "/index.html", "/about", "/contact", "/login",
    "/api/v1/status", "/api/v1/users", "/dashboard",
    "/static/css/main.css", "/static/js/app.js",
    "/favicon.ico", "/robots.txt", "/sitemap.xml",
    "/wp-login.php", "/admin/", "/.env",
]

DNS_NAMES = [
    "mail.victim-corp.net", "vpn.victim-corp.net",
    "cdn.victim-corp.net", "updates.microsoft.com",
    "ocsp.pki.goog", "fonts.googleapis.com",
    "api.github.com", "pypi.org",
]

SSH_USERS = ["root","admin","ubuntu","deploy","test","guest","oracle","postgres"]

# ─── Timestamp helper ──────────────────────────────────────────────────────────
BASE_DT = datetime.datetime(2025, 4, 28, 0, 0, 0)

def ts(delta_seconds: int) -> str:
    dt = BASE_DT + datetime.timedelta(seconds=delta_seconds)
    return dt.strftime("%Y-%m-%d %H:%M:%S")

def syslog_ts(delta_seconds: int) -> str:
    dt = BASE_DT + datetime.timedelta(seconds=delta_seconds)
    return dt.strftime("%b %d %H:%M:%S")

# ─── Line generators ──────────────────────────────────────────────────────────

def apache_line(t, ip, method, path, status, size, ua=None, referer="-"):
    if ua is None:
        ua = random.choice(NORMAL_UA)
    return (f'{ts(t)} {VICTIM_SERVER} apache2[{random.randint(1000,9999)}]: '
            f'{ip} - - [{syslog_ts(t)} +0000] '
            f'"{method} {path} HTTP/1.1" {status} {size} '
            f'"{referer}" "{ua}"')

def auth_line(t, level, msg):
    return f'{ts(t)} {VICTIM_SERVER} sshd[{random.randint(3000,9999)}]: {level}: {msg}'

def cron_line(t, user, cmd):
    return (f'{ts(t)} {VICTIM_SERVER} CRON[{random.randint(1000,5000)}]: '
            f'(root) CMD ({cmd})')

def dns_line(t, client_ip, query, qtype="A"):
    return (f'{ts(t)} {VICTIM_SERVER} named[{random.randint(800,1200)}]: '
            f'queries: info: client @0x{random.randint(0,0xFFFFFF):06x} '
            f'{client_ip}#{random.randint(40000,65535)} ({query}): '
            f'query: {query} IN {qtype} + (127.0.0.1)')

# ─── Build log ─────────────────────────────────────────────────────────────────
lines = []
t = 0   # seconds from BASE_DT

# ── Phase 0: Normal background traffic (00:00 – 03:00) ────────────────────────
print("[*] Generating background noise ...")
rng = random.Random(42)

# Cron jobs (every ~5 min)
for minute in range(0, 180, 5):
    t_cron = minute * 60 + rng.randint(0, 30)
    lines.append((t_cron, cron_line(t_cron, "root",
        rng.choice([
            "/usr/sbin/logrotate /etc/logrotate.conf",
            "/usr/bin/find /tmp -mtime +7 -delete",
            "/usr/lib/update-notifier/apt-check --human-readable",
            "/usr/bin/certbot renew --quiet",
            "rsync -az /var/backups/ backup@10.0.0.5:/backups/",
        ]))))

# Normal web traffic
for _ in range(1800):
    t_req  = rng.randint(0, 10800)
    ip     = rng.choice(NORMAL_IPS)
    path   = rng.choice(WEB_PATHS)
    status = rng.choices([200, 304, 404, 301], weights=[70, 15, 10, 5])[0]
    size   = rng.randint(500, 45000)
    lines.append((t_req, apache_line(t_req, ip, "GET", path, status, size)))

# Normal DNS
for _ in range(600):
    t_dns = rng.randint(0, 10800)
    ip    = rng.choice(NORMAL_IPS)
    name  = rng.choice(DNS_NAMES)
    lines.append((t_dns, dns_line(t_dns, ip, name)))

# Normal SSH auth (legit users)
for _ in range(60):
    t_ssh = rng.randint(1800, 10800)
    user  = rng.choice(["alice","bob","carol","dave","sysops"])
    ip    = rng.choice(NORMAL_IPS[:10])
    lines.append((t_ssh, auth_line(t_ssh, "INFO",
        f"Accepted publickey for {user} from {ip} port {rng.randint(40000,65000)} ssh2")))

# SSH brute-force bots (20 bots, ~30 attempts each)
for bot_ip in BOTS:
    for _ in range(rng.randint(20, 40)):
        t_bot  = rng.randint(0, 10800)
        user   = rng.choice(SSH_USERS)
        port   = rng.randint(40000, 65000)
        lines.append((t_bot, auth_line(t_bot, "WARNING",
            f"Failed password for {user} from {bot_ip} port {port} ssh2")))

# ── Red herring: SQLmap flood (01:00 – 02:30) ─────────────────────────────────
print("[*] Generating red-herring SQLmap attacker ...")
SQLI_PATHS = [
    "/login?user=admin'--",
    "/search?q=1' OR '1'='1",
    "/api/users?id=1 UNION SELECT NULL,NULL--",
    "/product?id=1; DROP TABLE users--",
    "/index.php?cat=1' AND SLEEP(5)--",
    "/admin/login?user='+OR+1=1--",
    "/api/v1/data?filter=1'%20OR%20'1'%3D'1",
    "/wp-admin/admin-ajax.php?action=query&sql=SELECT+@@version",
]
for _ in range(1200):
    t_sq   = rng.randint(3600, 9000)
    path   = rng.choice(SQLI_PATHS)
    status = rng.choices([403, 500, 400], weights=[60, 25, 15])[0]
    lines.append((t_sq, apache_line(t_sq, REDHERRING_IP, "GET", path, status,
                                    rng.randint(100, 800), ua=SQLMAP_UA)))
    # Also generate some WAF block log lines
    if rng.random() < 0.3:
        lines.append((t_sq+1, (
            f'{ts(t_sq+1)} {VICTIM_SERVER} ModSecurity[{rng.randint(4000,9000)}]: '
            f'[msg "SQL Injection Attack Detected"] [severity "CRITICAL"] '
            f'[id "942100"] [uri "{path}"] [ip "{REDHERRING_IP}"]'
        )))

# ── Stage 1: APT Web — Directory Traversal to steal SSH key (03:15) ───────────
print("[*] Embedding APT Stage 1: Directory Traversal ...")
STAGE1_T = 11700   # 03:15:00

# Reconnaissance requests
for i, path in enumerate(["/", "/.git/", "/server-status", "/phpinfo.php"]):
    lines.append((STAGE1_T + i*30, apache_line(STAGE1_T + i*30,
        APT_IP_WEB, "GET", path,
        200 if path == "/" else 403,
        rng.randint(800, 2000))))

# The actual traversal — heavily URL-encoded path to /etc/passwd first
traversal_passwd = (
    "/cgi-bin/report.py?file="
    "%2e%2e%2f%2e%2e%2f%2e%2e%2f%2e%2e%2f%65%74%63%2f%70%61%73%73%77%64"
)
lines.append((STAGE1_T + 150, apache_line(STAGE1_T + 150,
    APT_IP_WEB, "GET", traversal_passwd, 200, 2847)))

# Then steal the SSH private key
traversal_sshkey = (
    "/cgi-bin/report.py?file="
    "%2e%2e%2f%2e%2e%2f%2e%2e%2f%68%6f%6d%65%2f%73%79%73%6f%70%73%2f"
    "%2e%73%73%68%2f%69%64%5f%72%73%61"
)
lines.append((STAGE1_T + 210, apache_line(STAGE1_T + 210,
    APT_IP_WEB, "GET", traversal_sshkey, 200, 3369)))

# ── Stage 2: APT SSH — Login with stolen key (04:02) ──────────────────────────
print("[*] Embedding APT Stage 2: SSH login with stolen key ...")
STAGE2_T = 14520   # 04:02:00

lines.append((STAGE2_T,
    auth_line(STAGE2_T, "INFO", f"Connection from {APT_IP_SSH} port 43217")))
lines.append((STAGE2_T + 2,
    auth_line(STAGE2_T+2, "INFO",
              f"Accepted publickey for sysops from {APT_IP_SSH} port 43217 ssh2: "
              f"RSA SHA256:xK8mP2nQ9rT4vW7yZ1aB3cD5eF6gH0iJ2kL4mN6oP8")))
lines.append((STAGE2_T + 4,
    f'{ts(STAGE2_T+4)} {VICTIM_SERVER} sshd[7821]: INFO: '
    f'pam_unix(sshd:session): session opened for user sysops by (uid=0)'))
lines.append((STAGE2_T + 12,
    f'{ts(STAGE2_T+12)} {VICTIM_SERVER} sudo[7834]: INFO: '
    f'sysops : TTY=pts/2 ; PWD=/home/sysops ; USER=root ; COMMAND=/bin/bash'))
lines.append((STAGE2_T + 25,
    f'{ts(STAGE2_T+25)} {VICTIM_SERVER} bash[7841]: INFO: '
    f'sysops executed: cat /etc/shadow | gzip | base64 > /dev/shm/.s'))
lines.append((STAGE2_T + 40,
    f'{ts(STAGE2_T+40)} {VICTIM_SERVER} bash[7842]: INFO: '
    f'sysops executed: nmap -sn 10.0.0.0/24 2>/dev/null'))

# ── Stage 3: DNS Tunneling exfiltration (04:30 – 05:10) ───────────────────────
print("[*] Embedding APT Stage 3: DNS Tunneling ...")
STAGE3_T = 16200   # 04:30:00

# Mix in 40 normal DNS queries between each flag chunk to blend in
def add_normal_dns_block(start_t, count=40):
    for i in range(count):
        t_d = start_t + i * rng.randint(30, 90)
        ip  = rng.choice(NORMAL_IPS)
        nm  = rng.choice(DNS_NAMES)
        lines.append((t_d, dns_line(t_d, ip, nm)))

add_normal_dns_block(STAGE3_T, 40)

for idx, part in enumerate(FLAG_PARTS):
    t_exfil = STAGE3_T + (idx + 1) * 600 + rng.randint(-10, 10)
    subdomain = f"{part}.{C2_DOMAIN}"
    lines.append((t_exfil, dns_line(t_exfil, APT_IP_SSH, subdomain, "TXT")))
    # Normal DNS after each tunnel query
    add_normal_dns_block(t_exfil + 5, 20)

# SSH session close
STAGE3_END = STAGE3_T + 3600
lines.append((STAGE3_END,
    auth_line(STAGE3_END, "INFO",
              f"Received disconnect from {APT_IP_SSH} port 43217: 11 disconnected by user")))
lines.append((STAGE3_END + 2,
    f'{ts(STAGE3_END+2)} {VICTIM_SERVER} sshd[7821]: INFO: '
    f'pam_unix(sshd:session): session closed for user sysops'))

# ── More background filler (05:00 – 23:59) ────────────────────────────────────
print("[*] Generating remaining background filler ...")
remaining_needed = max(0, 5000 - len(lines))
for _ in range(remaining_needed + 500):
    t_r = rng.randint(0, 86399)
    roll = rng.random()
    if roll < 0.55:
        ip  = rng.choice(NORMAL_IPS)
        path = rng.choice(WEB_PATHS)
        st  = rng.choices([200,304,404,301], weights=[70,15,10,5])[0]
        sz  = rng.randint(500,45000)
        lines.append((t_r, apache_line(t_r, ip, "GET", path, st, sz)))
    elif roll < 0.70:
        ip  = rng.choice(NORMAL_IPS)
        nm  = rng.choice(DNS_NAMES)
        lines.append((t_r, dns_line(t_r, ip, nm)))
    elif roll < 0.80:
        t_c = (t_r // 300) * 300
        cmd = rng.choice([
            "/usr/sbin/logrotate /etc/logrotate.conf",
            "/usr/bin/updatedb",
            "/sbin/e2fsck -C 0 /dev/sda1",
            "sh /usr/lib/apt/apt.systemd.daily install",
        ])
        lines.append((t_c, cron_line(t_c, "root", cmd)))
    else:
        bot = rng.choice(BOTS)
        usr = rng.choice(SSH_USERS)
        p   = rng.randint(40000,65000)
        lines.append((t_r, auth_line(t_r, "WARNING",
            f"Failed password for {usr} from {bot} port {p} ssh2")))

# ── Sort and write ─────────────────────────────────────────────────────────────
lines.sort(key=lambda x: x[0])
out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "server_access.log")
with open(out_path, "w", encoding="utf-8") as f:
    for _, line in lines:
        f.write(line + "\n")

print(f"[+] Written {len(lines)} lines to {out_path}")
print()
print("=== SOLVE SUMMARY ===")
print(f"  APT Stage 1 IP  : {APT_IP_WEB}  (directory traversal)")
print(f"  APT Stage 2 IP  : {APT_IP_SSH}  (SSH stolen key login)")
print(f"  C2 Domain       : {C2_DOMAIN}")
print(f"  Red Herring IP  : {REDHERRING_IP}  (SQLmap noise)")
print(f"  Flag parts b32  : {FLAG_PARTS}")
print(f"  Reassembled     : {FLAG}")
print()
print("DNS tunnel queries to find:")
for p in FLAG_PARTS:
    print(f"  {p}.{C2_DOMAIN}")
