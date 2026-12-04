# Recovery notes

These steps are for experienced users. The normal install path is in [docs/install.md](install.md) and does not need a serial console.

## Before any write

Back up the firmware partition and the bootloader environment. Store the backup outside the router and verify its size and checksum. A backup taken after a bad write is not useful.

Write down the current partition table from `/proc/mtd`. The firmware partition on this unit was `mtdblock2`. Confirm the layout on your own router before writing anything.

## What worked here

The stock web updater rejected the DD-WRT CHK. A shell on the stock firmware was used instead. The firmware file was copied to the router, then written directly to the firmware MTD with `cat`. The router rebooted into DD-WRT on the first attempt.

The shape of the command was:

```sh
cat firmware.trx > /dev/mtdblock2
```

Do not run that command until the image and the destination are both verified. A wrong destination can destroy the bootloader.

## CFE auto TFTP

CFE can load a file named `vmlinuz` from a TFTP server at boot. This was used during development to boot a RAM only kernel and shell. It writes nothing to NAND, so it is useful when testing a recovery image.

The RAM boot needed a DD-WRT kernel with the Ethernet and switch drivers built in. A kernel that only had a serial console was not enough for practical recovery.

## Bricked or unresponsive unit

Start with the Netgear TFTP recovery procedure. Use the exact stock firmware for R7000P, keep the Ethernet connection stable and allow several minutes. If the bootloader accepts the file, the router should boot stock firmware again.

If TFTP fails, the bootloader can be reached over serial, but timing is sensitive. The stock CFE prompt does not wait long. A USB UART adapter at 3.3 V is needed, never 5 V.

## After recovery

Restore the NAND backup if the firmware image is known good. Flash DD-WRT again only after verifying the board identity and the image checksum. Reapply the Entware startup script after the router boots.

## What not to do

Do not flash an R8000 image into an R7000P. Do not skip the backup. Do not interrupt power during a write. Do not run `mtd erase` on a partition you have not identified.
