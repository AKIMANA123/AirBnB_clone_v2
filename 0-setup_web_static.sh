#!/usr/bin/env bash
# Sets up web servers for the deployment of web_static

set -e

apt-get update -y
apt-get install -y nginx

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
chown -R ubuntu:ubuntu /data/

NGINX_CONF="/etc/nginx/sites-available/default"
if [ ! -f "$NGINX_CONF" ]; then
  NGINX_CONF="/etc/nginx/nginx.conf"
fi

if ! grep -q "location /hbnb_static/" "$NGINX_CONF"; then
  sed -i '/server_name _;/a \
\
    location /hbnb_static/ {\
        alias /data/web_static/current/;\
    }' "$NGINX_CONF"
fi

service nginx restart || systemctl restart nginx
exit 0
