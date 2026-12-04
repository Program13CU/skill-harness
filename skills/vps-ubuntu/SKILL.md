---
name: vps-ubuntu
description: "Administra servidores VPS con Ubuntu desde cero: acceso SSH con claves, usuarios y sudo, firewall, hardening, nginx, certificados, servicios systemd, despliegues y monitorizacion. Usala al preparar un servidor nuevo, endurecerlo o diagnosticar un servicio caido."
category: infraestructura
tags: ["ubuntu", "vps", "ssh", "nginx", "systemd", "ufw", "hardening"]
---

# Administracion de VPS con Ubuntu

## Cuando usar
- Provisionar un VPS nuevo (22.04 / 24.04 LTS).
- Endurecer un servidor ya en produccion.
- Desplegar o depurar una aplicacion (nginx + systemd).
- Diagnosticar lentitud, caidas o consumo anomalo.

## Puesta a punto inicial (en este orden)
```bash
# 1. actualizar
apt update && apt -y upgrade && apt -y install ufw fail2ban unattended-upgrades htop

# 2. usuario no-root con sudo
adduser deploy && usermod -aG sudo deploy

# 3. copiar tu clave al usuario nuevo (desde tu equipo)
ssh-copy-id -i ~/.ssh/id_ed25519.pub deploy@IP

# 4. desactivar password en SSH (tras comprobar que la clave funciona)
sudo sed -i 's/^#\?PasswordAuthentication.*/PasswordAuthentication no/' /etc/ssh/sshd_config
sudo sed -i 's/^#\?PermitRootLogin.*/PermitRootLogin no/' /etc/ssh/sshd_config
sudo systemctl reload ssh

# 5. firewall: solo lo necesario
sudo ufw default deny incoming
sudo ufw allow 22/tcp
sudo ufw allow 80,443/tcp
sudo ufw enable

# 6. fail2ban para SSH
sudo systemctl enable --now fail2ban
sudo fail2ban-client status sshd
```
- **Nunca cierres la sesion SSH actual** hasta haber abierto otra y confirmado el acceso.
- `unattended-upgrades` para parches de seguridad: no lo desactives.

## Servicio con systemd
```ini
# /etc/systemd/system/miapp.service
[Unit]
Description=Mi API
After=network.target

[Service]
Type=simple
User=deploy
WorkingDirectory=/srv/miapp
EnvironmentFile=/etc/miapp.env
ExecStart=/srv/miapp/venv/bin/python -m uvicorn app:app --host 127.0.0.1 --port 8000
Restart=on-failure
RestartSec=3
NoNewPrivileges=true
PrivateTmp=true

[Install]
WantedBy=multi-user.target
```
```bash
sudo systemctl daemon-reload && sudo systemctl enable --now miapp
sudo systemctl status miapp --no-pager
journalctl -u miapp -f --since "10 min ago"
```
- La app escucha en `127.0.0.1`; nginx hace de frontal. No expongas el puerto de la app.
- Secretos en `/etc/miapp.env` con `chmod 600` y propietario root.

## nginx + TLS
```nginx
server {
  listen 443 ssl http2;
  server_name ejemplo.com;
  ssl_certificate     /etc/letsencrypt/live/ejemplo.com/fullchain.pem;
  ssl_certificate_key /etc/letsencrypt/live/ejemplo.com/privkey.pem;

  location / {
    proxy_pass http://127.0.0.1:8000;
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
  }
}
```
```bash
sudo apt -y install certbot python3-certbot-nginx
sudo certbot --nginx -d ejemplo.com -d www.ejemplo.com
sudo certbot renew --dry-run
```
- Redirige 80 → 443 y activa HSTS cuando el TLS este estable.

## Diagnostico rapido
```bash
df -h; free -h; uptime                  # disco, memoria, carga
sudo ss -tulpn                          # puertos abiertos y quien los usa
sudo journalctl -p err -b --no-pager    # errores del arranque actual
top -o %CPU; iotop -o                   # CPU y disco
sudo nginx -t && sudo systemctl reload nginx
curl -sI http://127.0.0.1:8000/health   # la app responde localmente?
```
- Si nginx da 502: la app no escucha o el puerto no coincide.
- Si el disco se llena: `du -xh /var | sort -h | tail -20` (logs y caches primero).

## Copias y despliegue
- `rsync` para subir artefactos; `docker` **no** es requisito (y aqui no se usa).
- Copias con `restic`/`borg` a almacenamiento externo, cifradas y con prueba de restauracion.
- Despliegue en dos pasos: subir a `releases/<fecha>/` y cambiar el symlink `current`;
  despues `systemctl restart`. Permite volver atras en segundos.

## Errores tipicos
- Abrir el puerto de la base de datos "para conectarme desde casa".
- `chmod 777` para resolver permisos.
- nginx y la app sirviendo el mismo puerto.
- No fijar zona horaria (`timedatectl set-timezone America/Havana`).
- Actualizar el kernel y reiniciar sin ventana acordada.

## Referencias
- Ubuntu Server guide: https://ubuntu.com/server/docs
- systemd: https://www.freedesktop.org/software/systemd/man/
- nginx: https://nginx.org/en/docs/