<p align="center"><img src="images/title.png" alt="Netgear R7000P running DD-WRT" width="980"></p>

# Netgear R7000P: old hardware, useful again

**Project and packaging: [@ImAthanasia](https://github.com/ImAthanasia).**
**Start here: [what this router can do now](docs/use-cases.md).**

<p>
<img src="images/badges/ddwrt.svg" alt="DD-WRT r66387"> <img src="images/badges/kernel.svg" alt="kernel 4.4.302"> <img src="images/badges/soc.svg" alt="BCM4708C0"> <img src="images/badges/ram.svg" alt="256 MB RAM"> <img src="images/badges/flash.svg" alt="128 MB NAND"> <img src="images/badges/wifi.svg" alt="AC2300, radios on by default">
</p>

This repository documents a Netgear Nighthawk R7000P running DD-WRT r66387 from NAND. The original firmware is gone. A 4 GB USB stick, included with the unit, holds Entware and the extra applications.

The router keeps its Wi-Fi radios on by default. It also works as a Gigabit router, DNS filter, file server and small media server. Wi-Fi can be disabled in the DD-WRT panel if a wired-only setup is wanted. OpenWrt is not supported on this model in any usable form, so this project stays with DD-WRT.

<p align="center"><img src="images/collage.png" alt="Screenshots from the running router" width="980"></p>

## What it does now

AdGuard Home answers DNS on the LAN and blocks a local test blocklist. dnsmasq keeps DHCP and listens on port 5353. Entware adds Samba, MiniDLNA, Transmission, FileBrowser, htop, Python 3, Tailscale and a few other packages. Five of those start at boot. Heavier daemons are installed but disabled so the router stays within its memory budget.

| Use | Service |
|---|---|
| Block ads and trackers for every wired device | AdGuard Home on DNS port 53 |
| Share files over the network | Samba guest share from the USB stick |
| Serve media to TVs and players | MiniDLNA |
| Download torrents | Transmission web UI |
| Browse the USB stick from a browser | FileBrowser |
| Keep a remote access option ready | Tailscale, installed but not signed in |

The full list is in [docs/services.md](docs/services.md).

## Hardware

| | |
|---|---|
| SoC | Broadcom BCM4708C0, 2 Cortex-A9 cores at 1 GHz |
| RAM | 256 MB |
| Flash | 128 MB NAND |
| Wi-Fi | BCM4365E 5 GHz and BCM4360 2.4 GHz, 3x3, AC2300 class |
| Ethernet | 1 WAN and 4 LAN, all Gigabit |
| USB | 1 USB 3.0 and 1 USB 2.0 |
| Firmware | DD-WRT v3.0-r66387 std, Linux 4.4.302 |
| Extra storage | 4 GB ext4 USB stick labelled `Optware`, mounted at `/opt` |

## Downloads

The [latest release](https://github.com/imathanasia/netgear-r7000p-ddwrt-entware/releases/latest) has the two DD-WRT images used in this project:

- `ddwrt-r66387-factory-to-dd-wrt.chk` for the first flash from Netgear firmware.
- `ddwrt-r66387-webflash.bin` for later DD-WRT upgrades.
- `SHA256SUMS` for both images.
- A zip archive of this repository.

The `v1.2-custom` release is the current custom image. It changes defaults only: dark UI, radios on, LAN 192.168.1.1, DHCP server on, USB and Entware autostart, SSH, boot wait and a project badge. Applications stay on the USB stick under Entware. See [docs/custom-build.md](docs/custom-build.md) and [docs/firmware.md](docs/firmware.md).

The custom image is statically verified and has not been written to NAND. Flash it only if you accept that hardware testing is still pending.

## Install

The normal route uses the Netgear web interface and a `factory-to-dd-wrt.chk` file from the DD-WRT R7000P folder. No serial console is needed. The steps are written for someone doing this for the first time in [docs/install.md](docs/install.md).

This particular unit rejected third party uploads through the stock web interface. The successful flash used a stock shell and a verified NAND backup. That path is documented in [docs/recovery.md](docs/recovery.md) and is meant for experienced users. Make a backup before any write.

## Findings

The project log is condensed in [docs/discoveries.md](docs/discoveries.md). It covers what worked, what failed and why OpenWrt was dropped. Screenshots were checked with OCR and sanitised before publishing, as described in [docs/sanitization.md](docs/sanitization.md).

A Polish sale description with three title options is in [docs/sale-pl.md](docs/sale-pl.md).
