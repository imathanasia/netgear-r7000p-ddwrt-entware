# Which firmware file to use

The `v1.0` release mirrors official DD-WRT r66387. The `v1.1-custom` release contains our image. It keeps the original kernel and changes the rootfs defaults. See [custom-build.md](custom-build.md).

The custom work in this project was a RAM boot experiment for learning how CFE hands over to a kernel. It was never written to NAND. The router you are looking at runs stock DD-WRT r66387 with the applications on the USB stick under Entware.

| File | Release | Use when |
|---|---|---|
| `ddwrt-r66387-factory-to-dd-wrt.chk` | v1.0 | First flash from Netgear stock firmware |
| `ddwrt-r66387-webflash.bin` | v1.0 | Upgrade from DD-WRT |
| `r7000p-ddwrt-custom.chk` | v1.1-custom | First flash from Netgear stock firmware |
| `r7000p-ddwrt-custom-webflash.bin` | v1.1-custom | Upgrade from DD-WRT |
| `SHA256SUMS` | each release | Before any flash |
| Source zip | each release | Never flash, documentation and scripts only |

The custom image is statically verified and has not been written to NAND. Hardware testing is still pending. Flash it only if you accept that risk.

Flash a `.chk` file only from Netgear stock firmware. Flash a `.bin` file only from DD-WRT. Do not use R7000 or R8000 files on an R7000P.
