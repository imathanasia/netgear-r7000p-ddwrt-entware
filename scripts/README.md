# Scripts

`enable-media-stack.sh` enables the five Entware services that are meant to run at boot. Run it as root on the router after `/opt` is mounted. It renames `DISABLED-S*` files back to `S*` and restarts `rc.unslung`.

`entware-packages.txt` lists the packages installed on the included USB stick. Those packages are not firmware binaries and are safe to publish.

`build-custom.py` rebuilds the custom image from an official r66387 CHK and an extracted rootfs tree. It verifies checksums before writing new images. The build paths at the top of the file are local to the build host and should be set before running it.
