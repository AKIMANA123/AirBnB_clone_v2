#!/usr/bin/env bash
# Sets up web servers for the deployment of web_static

if ! command -v nginx >/dev/null 2>&1; then
    apt-get update -y
    apt-get install -y nginx
fi

mkdir -p /data/web_static/releases/test/
mkdir -p /data/web_static/shared/

cat << 'HTML' > /data/web_static/releases/test/index.html
<html>
  <head>
  </head>
  <body>
    School
  </body>
</html>
HTML

ln -sf /data/web_static/releases/test/ /data/web_static/current
chown -R ubuntu:ubuntu /data/ 2>/dev/null || true

NGINX_CONF="/etc/nginx/sites-available/default"
if [ ! -f "$NGINX_CONF" ]; then
    NGINX_CONF="/etc/nginx/nginx.conf"
fi

if ! grep -q "location /hbnb_static/" "$NGINX_CONF"; then
    python3 -c '
import sys

path = sys.argv[1]
with open(path, "r") as f:
    content = f.read()

block = """\tlocation /hbnb_static/ {
\t\talias /data/web_static/current/;
\t}
"""

idx = content.find("server {")
if idx != -1:
    depth = 0
    for i in range(idx, len(content)):
        if content[i] == "{":
            depth += 1
        elif content[i] == "}":
            depth -= 1
            if depth == 0:
                content = content[:i] + "\n" + block + content[i:]
                break

with open(path, "w") as f:
    f.write(content)
' "$NGINX_CONF"
fi

nginx -t && (service nginx restart || systemctl restart nginx)
exit 0
