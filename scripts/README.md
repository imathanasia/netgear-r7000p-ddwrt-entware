# Scripts

`enable-media-stack.sh` enables the five Entware services that are meant to run at boot. Run it as root on the router after `/opt` is mounted. It renames `DISABLED-S*` files back to `S*` and restarts `rc.unslung`.

`entware-packages.txt` lists the packages installed on the included USB stick. Those packages are not firmware binaries and are safe to publish.
