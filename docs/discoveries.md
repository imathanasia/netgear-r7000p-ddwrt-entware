# Findings and discoveries

This page collects the parts of the investigation that are useful to the next person. Hardware facts come from the running router, DD-WRT output and Netgear documentation. Inferences are marked as such.

## Verified facts

| Topic | Finding |
|---|---|
| Board identity | R7000P, FCC ID PY316200351, Broadcom BCM4708C0, 1 GHz dual Cortex-A9 |
| Memory and flash | 256 MB RAM, 128 MB NAND |
| Radios | BCM4365E for 5 GHz and BCM4360 for 2.4 GHz, both 3x3 |
| DD-WRT support | R7000P has its own DD-WRT build folder. Board ID in the CHK matched `U12H270T20_NETGEAR` |
| Kernel | DD-WRT r66387 runs Linux 4.4.302 and boots from NAND |
| Ethernet | DD-WRT tree needed `CONFIG_ET=y`, `CONFIG_B53=y` and `CONFIG_B53_SRAB_DRIVER=y` for this SoC |
| CFE netboot | Auto TFTP with a kernel named `vmlinuz` booted a RAM shell. CFE prompt `boot -raw` was unreliable |
| NAND write | Writing the TRX to the firmware MTD from a stock shell worked and the router booted DD-WRT on the first attempt |
| Web upload on this unit | The stock web interface rejected the third party CHK with "incorrect firmware". Version and region patching did not help |
| Recovery file | A stock kernel file was kept for CFE auto TFTP recovery and was not needed |
| Wi-Fi control | Both radios were disabled through the DD-WRT wireless page and stayed off after reboot |
| Entware | Standard ARMv7 AdGuard binary crashed with `Illegal instruction`. The no hardware float build works |
| DNS layout | dnsmasq on 5353 and AdGuard Home on 53 gives working DNS filtering with per client logs |
| USB storage | ext4 labelled `Optware` mounts at `/opt` after boot and survives a factory reset |
| Autostart | `rc_startup` loads ext4, mounts `/opt` and runs Entware `rc.unslung` |

## What worked

The stock shell write was the only method that flashed this specific unit. A full NAND backup was made first. The router then booted DD-WRT without serial help.

The DD-WRT CHK includes the Broadcom DHD driver, so the radios are available after a normal flash. The v1.1 custom image disabled them on purpose. v1.2 corrects that and restores AP mode.

Entware runs from USB and gives the router far more software than the 28 MB root filesystem could hold. Installing applications did not require a firmware rebuild.

## What failed

| Attempt | Result |
|---|---|
| Netgear GUI upload of third party CHK | Rejected by the stock updater |
| Version and region checksum patch | Still rejected, extra validation exists |
| NMRP flash | No response from this unit |
| TFTP recovery window | Too narrow in practice |
| CFE prompt via serial | Timing sensitive and unreliable without a console |
| OpenWrt kernels | Booted to garbage or no console under CFE handover |
| Standard AdGuard ARMv7 binary | `Illegal instruction` on this CPU |
| Redirecting LAN DNS with NAT | Would hide client addresses in AdGuard logs |
| USB 3.0 port | Did not enumerate the test stick on this build |

## OpenWrt decision

OpenWrt has no supported R7000P profile. A custom DTS and several kernel variants were tested. The kernels either failed before the console came up or handed over badly from CFE. Broadcom Wi-Fi stayed the main blocker. DD-WRT has a maintained R7000P target and was the practical choice.

## Reset behaviour

A factory reset clears NVRAM. The USB stick stays intact. After a reset, USB support must be enabled again and the startup script restored. Without that, `/opt` does not mount and no Entware service starts.

## Safety notes

Make a NAND backup before any write. Verify the image checksum and board folder. Do not use files from R8000 or R7000 for the first flash. A wrong image or a power cut during the write can brick the router.

This repository documents one working setup. It is not a promise that every R7000P will accept the same GUI or shell path.
