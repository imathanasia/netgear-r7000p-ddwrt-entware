# Custom R7000P image

This image is our build. It starts from the official DD-WRT r66387 CHK and changes only the squashfs rootfs. The kernel and CFE handover stay byte-identical.

## Changes

- `router_style_dark=1` so the dark GUI is the default after reset.
- `router_name=R7000P IAS` for visible branding.
- `wl0_radio=0`, `wl1_radio=0`, `wl2_radio=0`.
- `wl0_net_mode=disabled`, `wl1_net_mode=disabled`, `wl2_net_mode=disabled`.
- `usb_enable=1`, `usb_storage=1`, `usb_automnt=1`.
- `enable_jffs2=1`.
- `sshd_enable=1`.
- `boot_wait=on` for CFE recovery.
- `rc_startup` waits for a mounted USB partition with `/opt/etc/init.d/rc.unslung`, bind mounts it to `/opt`, then starts Entware services.
- `/etc/project-badge` records the project and packaging credit.

Applications stay on the included USB stick. They are not baked into NAND.

## Build inputs

- `ddwrt-r66387-factory-to-dd-wrt.chk`, sha256 `64bdedb37afd2f3fad4997018f1ad4cdcecf04f36c15f241a729e4b1ef5fecc0`.
- DD-WRT r66387 squashfs, xz, 256 KiB blocks, little endian.
- Netgear `HDR0` TRX header and `0x2a23245e` CHK header, both preserved.
- Board ID `U12H270T20_NETGEAR`.

## Verification

The official CHK was used to prove the checksum math before any edit. The same code then verified the custom image:

- TRX CRC is inverted zlib CRC32 over bytes 12 onward.
- CHK kernel and image checksums use the Netgear two-accumulator sum over the whole TRX.
- Header checksum uses the same sum over the 40 byte header with its checksum zeroed, plus the board ID.
- `patchchk` reads the custom CHK with the expected board ID and size.
- `binwalk` sees the same TRX and squashfs layout.
- `unsquashfs` extracts the custom tree and `diff -r` against the build tree is clean.

## Files

- `r7000p-ddwrt-custom.chk`: first flash from Netgear stock firmware.
- `r7000p-ddwrt-custom-webflash.bin`: upgrade from DD-WRT.

## Status

The image is statically verified. It has not been written to NAND. A CFE RAM boot test is the next hardware step before anyone flashes it.
