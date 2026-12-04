# R7000P custom DD-WRT image design

## Intent

Build a flashable R7000P image that is clearly ours while keeping the working DD-WRT kernel and the Entware stack on the included USB stick. The image changes defaults and branding only.

## Goals

- Dark GUI style at first boot.
- Both radios on in AP mode at first boot and after a reset.
- USB storage and automount enabled by default.
- A startup hook that starts `/opt/etc/init.d/rc.unslung` when the labelled USB stick is present.
- A project badge or version suffix visible in the GUI.
- Factory `.chk` and webflash `.bin` artifacts with checksums.

## Non-goals

- No applications baked into NAND.
- No kernel change.
- No OpenWrt port.
- No NAND write until the user explicitly approves it.

## Approaches considered

1. Full DD-WRT source rebuild. Rejected. The Broadcom SDK is mostly binary, and the source build would produce a different firmware that still needs the Netgear CHK envelope work.
2. Unpack the official r66387 image, change only the squashfs rootfs, repack TRX and CHK. Selected. This keeps the known good kernel, CFE handover, board ID, and partition layout.

The consultant recommended option 2. Its claim that a full source rebuild loses the Netgear envelope is overstated, because DD-WRT has a `packet` tool for CHK files, but option 2 is still the smaller change for configuration work.

## Build sequence

1. Work on a copy of `ddwrt-r66387-factory-to-dd-wrt.chk`.
2. Map the 58 byte CHK header, TRX header, kernel slice and squashfs offset.
3. Extract the squashfs rootfs and record its compression and block size.
4. Change NVRAM defaults and add the startup hook and branding suffix.
5. Repack squashfs with the original parameters.
6. Rebuild TRX with the untouched original kernel slice and the new squashfs.
7. Rebuild CHK with the original board identity and a corrected header checksum.
8. Verify round trip extraction, header fields, checksums, and file list diff.
9. Stage the image for a RAM boot test. Do not write NAND before approval.

## Verification

- `binwalk` structure must match the official image.
- `unsquashfs -s` parameters must match the original.
- Extracted tree diff must show only intended changes.
- TRX length and CRC32 must be correct.
- CHK checksum verified with `patchchk`.
- RAM boot test before any NAND write.

## Rollback

The official r66387 CHK and webflash files stay untouched. The current router configuration and NAND backup remain the recovery point.
