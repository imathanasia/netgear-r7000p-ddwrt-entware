#!/bin/sh
set -e
for name in S88transmission S90minidlna S91smb S99filebrowser; do
  if [ -e "/opt/etc/init.d/DISABLED-$name" ]; then
    mv "/opt/etc/init.d/DISABLED-$name" "/opt/etc/init.d/$name"
  fi
  sed -i 's/^ENABLED=no/ENABLED=yes/' "/opt/etc/init.d/$name"
done
mkdir -p /opt/media
/opt/etc/init.d/rc.unslung restart
echo MEDIA_STACK_ENABLED
