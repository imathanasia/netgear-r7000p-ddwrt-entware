# What this router can do now

The R7000P in this project is wired first. Radios are off, DNS filtering is on, and the USB stick carries the extra software. Each scenario below maps to a service that is running or installed on the unit.

| Scenario | What runs |
|---|---|
| Use an old router as a main wired router | DD-WRT NAT, DHCP, five Gigabit ports |
| Block ads on phones, TVs and laptops | AdGuard Home on port 53, dnsmasq on 5353 for DHCP and local names |
| Share files with devices on the LAN | Samba guest share from `/opt/media` |
| Feed a TV or media player | MiniDLNA on port 8200, library under `/opt/media` |
| Download files without a PC running | Transmission on port 9091 |
| Manage USB files from a browser | FileBrowser on port 8080 |
| Prepare remote access later | Tailscale installed, not signed in |
| Check system load | htop from Entware |
| Enable more services | Nginx, PHP, aria2, Syncthing, dnscrypt-proxy, pixelserv and OpenSSH are installed but disabled |

## Wired first setup

Both radios are disabled in `Wireless -> Basic Settings`. DHCP still hands out the router address to clients. When the router is accessed only by cable, the DNS filter sees every device on the LAN and the wireless chipsets draw no power.

To turn Wi-Fi back on, set `Network Mode` to `AP` for both interfaces in the DD-WRT wireless page and apply. Check the local country settings before using a radio.

## Media stack

The included 4 GB stick is formatted as ext4 and labelled `Optware`. DD-WRT mounts it at `/opt` at boot. A startup script loads the ext4 module, mounts the partition and starts the enabled Entware services.

`/opt/media` is the shared folder. MiniDLNA and Samba point there. Add your own files to that folder and they become visible to DLNA clients and to the Samba share. Transmission stores its configuration under `/opt/etc/transmission`.

## DNS filtering

AdGuard Home listens on port 53. dnsmasq stays responsible for DHCP and listens on 5353. This keeps client addresses visible in AdGuard query logs. Redirecting all port 53 traffic with NAT would hide those addresses, so that route was not used.

The current blocklist is local and small. It is useful for a live demo and for proving that filtering works. A buyer can add public filter lists in the AdGuard web panel.

## Limits

The CPU is a 1 GHz dual core Broadcom part and memory is 256 MB. Streaming files from the USB stick works for normal media. Video transcoding does not. Do not expect the router to replace a NAS with Jellyfin or Plex. The installed services are deliberately split into running and disabled groups to keep memory free.
