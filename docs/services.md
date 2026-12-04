# Services and ports

The USB stick holds Entware. Five init scripts start at boot. Everything else is installed but disabled until needed.

| Service | Port | State | Notes |
|---|---|---|---|
| DD-WRT web interface | 80, 443 | running | Router management |
| SSH | 22 | running | Router shell |
| AdGuard Home web | 3000 | running | DNS filter dashboard |
| AdGuard Home DNS | 53 | running | LAN DNS, local blocklist |
| dnsmasq | 5353 | running | DHCP and local names |
| Samba | 139, 445 | running | Read only guest share from `/opt/media` |
| MiniDLNA | 8200 | running | DLNA server, SSDP on 1900 |
| Transmission | 9091 | running | Download client, web UI |
| FileBrowser | 8080 | running | File manager rooted at `/opt` |
| Tailscale | none | installed, disabled | Needs an auth key |
| aria2 | 6800 | installed, disabled | Downloader |
| Syncthing | 8384 | installed, disabled | File sync |
| Nginx | 80 | installed, disabled | Conflicts with DD-WRT web server |
| PHP-FPM | 9000 | installed, disabled | Only needed with Nginx |
| dnscrypt-proxy | 5354 | installed, disabled | Alternative encrypted DNS |
| pixelserv-tls | 80, 443 | installed, disabled | Conflicts with DD-WRT web server |
| OpenSSH server | 22 | installed, disabled | DD-WRT already runs SSH |

## Why dnsmasq listens on 5353

AdGuard Home needs port 53 to see the real client address. dnsmasq still handles DHCP and local names, so it moves to 5353. The two services do not fight over the same port. A NAT redirect from 53 to another port was avoided because AdGuard would then log the router as every client.

## Storage layout

| Path | Use |
|---|---|
| `/opt` | Entware root on the ext4 USB stick |
| `/opt/media` | Samba and MiniDLNA shared folder |
| `/opt/etc/AdGuardHome` | AdGuard config, query log and statistics |
| `/opt/etc/transmission` | Transmission settings and torrent list |
| `/opt/etc/filebrowser` | FileBrowser database and config |
| `/opt/etc/init.d` | Entware service scripts |

Files on the USB stick survive a factory reset. Router settings do not. After a reset, enable USB support again and restore the startup script.

## Startup script

The current startup script loads the ext4 module, mounts the labelled partition at `/opt` and runs `rc.unslung`. `rc.unslung` starts every enabled `S*` script in `/opt/etc/init.d`.

Scripts named `DISABLED-S*` are skipped. Rename one back to `S*` if you want to use it. Disable anything you enable if free memory drops below roughly 50 MB.

## Resource use after a clean boot

| Metric | Value |
|---|---|
| RAM used | about 68 MB |
| RAM available | about 106 MB |
| USB used | about 285 MB of 3.6 GB |
| Running services | AdGuard Home, dnsmasq, Samba, MiniDLNA, Transmission, FileBrowser |

The router has enough headroom for a few more services. It does not have enough memory for a full media server with transcoding.
