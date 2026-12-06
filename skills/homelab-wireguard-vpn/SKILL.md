---
name: homelab-wireguard-vpn
description: "Monta acceso remoto seguro a una red doméstica con WireGuard: servidor en Linux, Raspberry Pi o pfSense, generación de claves, pares por dispositivo, túnel dividido frente a túnel completo, DDNS y diagnóstico de handshakes que no suben. Úsala cuando pidan 'configurar WireGuard', 'acceder a mi NAS desde fuera', 'VPN para el móvil' o 'por qué no conecta el túnel'."
category: infraestructura
tags: ["wireguard", "vpn", "homelab", "redes", "linux", "nat", "acceso-remoto"]
---

# VPN WireGuard para el homelab

WireGuard es más simple de configurar que OpenVPN y más rápido que casi cualquier alternativa. Para acceder a la red de casa desde el móvil o el portátil es la opción por defecto.

Revisa cada comando antes de aplicarlo, sobre todo las reglas de reenvío de `iptables` y los permisos de los ficheros de clave, y haz los cambios en una ventana de mantenimiento.

## Cuándo usar

- Instalar un servidor WireGuard en una Raspberry Pi, un host Linux, pfSense o un router.
- Generar pares de claves y escribir los ficheros de configuración de cada cliente.
- Dar acceso remoto a la red doméstica desde el teléfono o el portátil.
- Decidir entre túnel dividido (solo el tráfico de casa) y túnel completo (todo el tráfico).
- Diagnosticar un túnel que no levanta o que levanta y no enruta.
- Si el problema es de direccionamiento interno, VLAN o DNS, eso es `automatizacion-redes` o `vps-ubuntu`.

## Cómo funciona

- Cada dispositivo tiene su par de claves (pública y privada); el servidor conoce la pública de cada cliente y el cliente conoce la del servidor más su `Endpoint` (IP:puerto).
- El tráfico va cifrado de extremo a extremo por UDP, sin servidor central ni autoridad de certificación.

## Servidor en Linux

```bash
sudo apt update && sudo apt install wireguard -y
sudo mkdir -p /etc/wireguard
sudo sh -c 'umask 077; wg genkey > /etc/wireguard/server_private.key'
sudo sh -c 'wg pubkey < /etc/wireguard/server_private.key > /etc/wireguard/server_public.key'
```

```ini
# /etc/wireguard/wg0.conf
[Interface]
Address = 10.8.0.1/24
ListenPort = 51820
PrivateKey = <clave_privada_del_servidor>

# Reglas de reenvio acotadas: solo el trafico de la VPN
PostUp   = iptables -A FORWARD -i wg0 -o eth0 -j ACCEPT
PostUp   = iptables -A FORWARD -i eth0 -o wg0 -m conntrack --ctstate RELATED,ESTABLISHED -j ACCEPT
PostUp   = iptables -t nat -A POSTROUTING -o eth0 -j MASQUERADE
PostDown = iptables -D FORWARD -i wg0 -o eth0 -j ACCEPT
PostDown = iptables -D FORWARD -i eth0 -o wg0 -m conntrack --ctstate RELATED,ESTABLISHED -j ACCEPT
PostDown = iptables -t nat -D POSTROUTING -o eth0 -j MASQUERADE

[Peer]
PublicKey = <clave_publica_del_movil>
AllowedIPs = 10.8.0.2/32

[Peer]
PublicKey = <clave_publica_del_portatil>
AllowedIPs = 10.8.0.3/32
```

```bash
sudo chmod 600 /etc/wireguard/wg0.conf
ip route show default                      # confirmar el nombre de la interfaz de salida

echo "net.ipv4.ip_forward=1" | sudo tee /etc/sysctl.d/99-wireguard.conf
sudo sysctl --system

sudo wg-quick up wg0
sudo systemctl enable wg-quick@wg0
```

- Sustituye `eth0` por tu interfaz real de salida; si no coincide, el túnel sube pero no enruta.
- Si no activas `net.ipv4.ip_forward`, el síntoma es el mismo: handshake correcto y cero tráfico hacia la red local.

## Configuración del cliente

- Genera el par en el propio dispositivo, o en el servidor y lo transfieres por un canal seguro: `umask 077; wg genkey | tee phone_private.key | wg pubkey > phone_public.key`. Para automatizar altas bastan `wg genkey`, `wg pubkey` y `wg genpsk`, con el material en ficheros de modo 600 y fuera de logs.

```ini
# phone_wg0.conf
[Interface]
PrivateKey = <clave_privada_del_movil>
Address = 10.8.0.2/32

[Peer]
PublicKey = <clave_publica_del_servidor>
Endpoint = tu-casa.ddns.net:51820
AllowedIPs = 192.168.1.0/24        # tunel dividido
PersistentKeepalive = 25
```

- `PersistentKeepalive = 25` es obligatorio en clientes móviles detrás de NAT: sin él, el túnel se cae al quedarse inactivo.

## Túnel dividido frente a túnel completo

| Modo | `AllowedIPs` | Qué enruta | Cuándo usarlo |
|---|---|---|---|
| Dividido | `192.168.1.0/24` | solo la red de casa | alcanzar el NAS y la Pi desde cualquier sitio |
| Completo | `0.0.0.0/0, ::/0` | todo el tráfico | aprovechar el DNS o el bloqueo de anuncios de casa |
| Dividido multi-subred | varias subredes separadas por comas | todas tus VLAN | el caso más habitual en homelab |

- El túnel completo convierte la subida de tu conexión doméstica en el cuello de botella de todo el tráfico del móvil. Con Pi-hole en casa, añade `DNS = 192.168.1.2` en el cliente para filtrar anuncios por el túnel.

## pfSense y OPNsense

```
VPN -> WireGuard -> Add Tunnel: Interface Keys Generate, Listen Port 51820, Address 10.8.0.1/24
Add Peer por cliente: Public Key del cliente y Allowed IPs 10.8.0.2/32
Interfaces -> Assignments -> Add (wg0) sin IP propia; WAN permite UDP 51820 entrante
Firewall de la interfaz WireGuard: permite las LAN que quieras alcanzar
```

## DDNS para IP dinámica

```sh
# /usr/local/bin/update-duckdns  (cron cada 5 min; incluye set -eu y . /etc/ddns.env)
curl --fail --silent --show-error --max-time 10 --get "https://www.duckdns.org/update" \
  --data-urlencode "domains=myhome" --data-urlencode "token=${DUCKDNS_TOKEN}" --data-urlencode "ip="
```

- Con Cloudflare, `qmcgaw/ddns-updater` con `env_file: ./ddns.env` evita el script; las credenciales van siempre en un fichero de entorno con modo 600, fuera del script y de git.

## Diagnóstico

```bash
sudo wg show                     # ultimo handshake por peer
sudo wg show wg0 public-key      # comparar con la clave del cliente
cat /proc/sys/net/ipv4/ip_forward ; dmesg | grep wireguard
sudo wg-quick down wg0 && sudo wg-quick up wg0
```

Orden de comprobación cuando el handshake es «never» o muy antiguo:

1. ¿El puerto UDP 51820 está abierto en el router o cortafuegos?
2. ¿La clave pública del servidor en el cliente es la correcta?
3. ¿Está activado el reenvío de IP en el servidor?
4. ¿El `AllowedIPs` del cliente cubre la IP de destino? Con `192.168.1.0/24` no llegarás a `192.168.3.5`.

## Errores típicos

- Guardar claves privadas en el control de versiones.
- Usar `AllowedIPs = 0.0.0.0/0` en el móvil sin pensar en la velocidad de subida de casa.
- Olvidar `PersistentKeepalive` en clientes móviles.
- Abrir el puerto en el cortafuegos y no activar el reenvío de IP.
- Poner una regla `FORWARD ACCEPT` genérica en lugar de acotar por interfaz y dirección.
- Apuntar `Endpoint` a una IP que cambia y no configurar DDNS.
- Dejar `wg0.conf` con permisos legibles por todos.
- Ignorar que `AllowedIPs` es a la vez lista de rutas y de pares permitidos.
- Cambiar la clave del servidor y no actualizar los clientes.

## Checklist antes de entregar

1. ¿El par de claves del servidor existe y los ficheros están en modo 600?
2. ¿`wg0.conf` tiene `Address`, `ListenPort` y `PrivateKey` correctos?
3. ¿Las reglas de reenvío apuntan a la interfaz de salida real?
4. ¿`net.ipv4.ip_forward=1` está aplicado y persiste tras reiniciar?
5. ¿Cada dispositivo tiene su propio par de claves?
6. ¿Los clientes móviles llevan `PersistentKeepalive = 25`?
7. ¿El `AllowedIPs` del cliente cubre exactamente lo que debe alcanzar?
8. ¿`wg show` muestra un handshake reciente en los dos extremos?
9. ¿El servicio arranca solo tras reiniciar el servidor?
10. ¿Las credenciales de DDNS viven en un fichero aparte y fuera de git?

## Continuar el trabajo

- `automatizacion-redes`: para el direccionamiento, las VLAN y las reglas del router.
- `vps-ubuntu`: si el servidor WireGuard es un VPS en lugar de un equipo de casa.
- `sistemas-fuera-de-red`: para tareas de administración sin conectividad pública.
- `devsecops`: para revisar la exposición de superficies de red antes de publicarlas.
- `kubernetes-operacion`: si además hay que alcanzar servicios del clúster desde fuera.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `homelab-wireguard-vpn` del repositorio
**affaan-m/everything-claude-code** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/everything-claude-code/HEAD/skills/homelab-wireguard-vpn/SKILL.md