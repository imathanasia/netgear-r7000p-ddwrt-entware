# Which firmware file to use

The files in the GitHub release are mirrors of the official DD-WRT r66387 build for `netgear-r7000P`. They are not a custom firmware build from this repository.

The custom work in this project was a RAM boot experiment for learning how CFE hands over to a kernel. It was never written to NAND. The router you are looking at runs the stock DD-WRT r66387 image. The extra applications live on the USB stick under Entware.

| File | Use when | Notes |
|---|---|---|
| `ddwrt-r66387-factory-to-dd-wrt.chk` | The router still runs Netgear stock firmware | First flash only |
| `ddwrt-r66387-webflash.bin` | The router already runs DD-WRT | Upgrade or reflash DD-WRT |
| `SHA256SUMS` | Before any flash | Checks that the files match this release |
| `r7000p-ddwrt-entware-v1.0-source.zip` | Never flash | Documentation and scripts only |

The router in this project is already on DD-WRT r66387, so neither image is an update for that unit. Reflashing the same build will not add features. The applications are on the USB stick and are already installed.

Checksums for the images:

```text
64bdedb37afd2f3fad4997018f1ad4cdcecf04f36c15f241a729e4b1ef5fecc0  ddwrt-r66387-factory-to-dd-wrt.chk
3a240d299608e00564ed2b6e7e0a045c927636872203010f692874093c91fe8a  ddwrt-r66387-webflash.bin
```

If you want a newer firmware, download the newest beta from the official DD-WRT `netgear-r7000P` folder and verify it before flashing. If you want a custom firmware with applications baked into NAND, that is a separate build and is not part of this release.

Flash the `.chk` file only from Netgear stock firmware. Flash the `.bin` file only from DD-WRT. Do not use R7000 or R8000 files on an R7000P.
