# Custom R7000P image v1.2

Use v1.2. The earlier v1.1 image left the radios off and must not be flashed.

This image is our build. It starts from the official DD-WRT r66387 CHK and changes only the squashfs rootfs. The kernel and CFE handover stay byte-identical.

## Defaults in v1.2

- `lan_ipaddr=192.168.1.1`, `lan_netmask=255.255.255.0`.
- `lan_proto=dhcp`, `dnsmasq_enable=1`, with `dhcp_start=192.168.1.64`, 190 leases and a 1440 minute lease time.
- `wl_radio=1`, `wl0_radio=1`, `wl1_radio=1`, `wl2_radio=1`.
- `wl0_mode=ap`, `wl1_mode=ap`, `wl2_mode=ap`.
- `wl0_net_mode=mixed`, `wl1_net_mode=mixed`, `wl2_net_mode=mixed`.
- `wl0_ssid=dd-wrt`, `wl1_ssid=dd-wrt`.
- `router_style_dark=1` so the dark GUI is the default after reset.
- `router_name=R7000P IAS`.
- USB storage and automount on, JFFS2 on, SSH on, `boot_wait=on`.
- `rc_startup` waits for a mounted USB partition with `/opt/etc/init.d/rc.unslung`, bind mounts it to `/opt`, then starts Entware services.
- `/etc/project-badge` records the project credit.

Applications stay on the included USB stick. They are not baked into NAND.

## Build inputs

- `ddwrt-r66387-factory-to-dd-wrt.chk`.
- DD-WRT r66387 squashfs, xz, 256 KiB blocks, little endian.
- Netgear `HDR0` TRX header and `0x2a23245e` CHK header, both preserved.
- Board ID `U12H270T20_NETGEAR`.

## Verification

The official CHK was used to prove the checksum math before any edit. The same code verified v1.2:

- TRX CRC is inverted zlib CRC32 over bytes 12 onward.
- CHK kernel and image checksums use the Netgear two-accumulator sum over the whole TRX.
- Header checksum uses the same sum over the 40 byte header with its checksum zeroed, plus the board ID.
- `patchchk` reads the custom CHK with the expected board ID and size.
- `binwalk` sees the same TRX and squashfs layout.
- `unsquashfs` extracts the custom tree and `diff -r` against the build tree is clean.
- The extracted `defaults.bin` was parsed again after packing. All LAN, DHCP and radio keys above matched the expected values.

## Files

- `r7000p-v1.2-custom.chk`: first flash from Netgear stock firmware.
- `r7000p-v1.2-custom-webflash.bin`: upgrade from DD-WRT.

## Status

The image is statically verified. It has not been written to NAND. A CFE RAM boot test is the next hardware step before anyone flashes it.
