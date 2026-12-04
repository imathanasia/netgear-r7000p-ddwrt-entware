# Which firmware file to use

Use `v1.2-custom` for our image. The `v1.1-custom` image is unsafe and must not be flashed because it left both radios off. The `v1.0` release mirrors official DD-WRT r66387.

The custom image keeps the original kernel and changes the rootfs defaults. See [custom-build.md](custom-build.md).

| File | Release | Use when |
|---|---|---|
| `ddwrt-r66387-factory-to-dd-wrt.chk` | v1.0 | First flash from Netgear stock firmware |
| `ddwrt-r66387-webflash.bin` | v1.0 | Upgrade from DD-WRT |
| `r7000p-v1.2-custom.chk` | v1.2-custom | First flash from Netgear stock firmware |
| `r7000p-v1.2-custom-webflash.bin` | v1.2-custom | Upgrade from DD-WRT |
| `SHA256SUMS` | each release | Before any flash |
| Source zip | each release | Never flash, documentation and scripts only |

The v1.2 defaults set LAN to 192.168.1.1/24, DHCP server on through `lan_proto=dhcp` and `dnsmasq_enable=1`, and both radios on in AP mode with mixed network mode. The extracted image was parsed again after packing and every key matched.

The image is statically verified and has not been written to NAND. Hardware testing is still pending. Flash it only if you accept that risk.

Flash a `.chk` file only from Netgear stock firmware. Flash a `.bin` file only from DD-WRT. Do not use R7000 or R8000 files on an R7000P.
