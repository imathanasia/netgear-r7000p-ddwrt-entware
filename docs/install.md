# Install DD-WRT without a serial cable

This guide uses the Netgear web interface. It applies to a stock R7000P that still boots into the original firmware. A serial cable is not needed.

## What you need

- The router and its original power supply.
- A computer connected by Ethernet to one of the LAN ports.
- The admin password for the stock router.
- The R7000P `factory-to-dd-wrt.chk` file from a DD-WRT beta build for `netgear-r7000P`. The [latest release](https://github.com/imathanasia/netgear-r7000p-ddwrt-entware/releases/latest) mirrors the build used here, with checksums.
- About 30 minutes and a stable power supply.

Do not use a file from the `netgear-r8000` folder and do not start with a `.bin` file. The `.chk` file is for the first flash from Netgear firmware. The `.bin` file is for later DD-WRT upgrades.

## Before you change anything

Connect only by cable. Turn off VPN software on the computer while flashing. Write down the current firmware version and save the router configuration if the stock interface offers a backup.

Download the firmware and check its SHA-256 value if the download page provides one. Keep a local copy. Do not flash a file whose name does not contain `r7000P` or `r7000p`.

## Flash

1. Open the stock router interface in a browser at `http://192.168.1.1`. Log in with the stock admin account.
2. Go to `Advanced`, then `Administration`, then `Router Upgrade`.
3. Choose the downloaded `factory-to-dd-wrt.chk` file.
4. Start the upload and wait. The router will reboot and may be unreachable for several minutes.
5. Do not press the power button and do not disconnect the cable during the update.
6. After the router comes back, open `http://192.168.1.1` again. DD-WRT asks you to set a username and password on first login.
7. Open `Setup` and confirm that the page shows DD-WRT and the build number.

If the interface rejects the file, stop there. Do not patch checksums at random and do not try files from other models. That unit needs the advanced path in [docs/recovery.md](recovery.md).

## First settings after boot

Set the router password before connecting it to the internet. In `Administration -> Management`, choose a dark style if you want the same look as the screenshots. In `Wireless -> Basic Settings`, leave both network modes on `Disabled` for a wired only setup or set them to `AP` to use Wi-Fi.

Enable USB support under `Services -> USB`: core USB support, USB storage and automatic drive mount. Plug in an ext4 stick labelled `Optware`. DD-WRT should mount it at `/opt`.

## Install the applications

Entware is installed on the USB stick. The package list in this project uses a local mirror during setup because the router has no WAN connection in the test setup. On a normal installation with internet access, use the standard Entware installer for `armv7sf-k3.2`.

The services that start at boot are Transmission, MiniDLNA, Samba, AdGuard Home and FileBrowser. They are enabled through init scripts in `/opt/etc/init.d`. Scripts renamed with a `DISABLED-` prefix stay installed but do not start.

## Check the result

- `Setup` page shows the DD-WRT build.
- `Services -> USB` shows the `Optware` partition mounted at `/opt`.
- AdGuard Home opens on port 3000 of the router address.
- FileBrowser opens on port 8080.
- Transmission opens on port 9091.

A factory reset clears router settings. The USB stick keeps its files, so Entware itself survives. After a reset you need to enable USB support again and restore the startup script.
