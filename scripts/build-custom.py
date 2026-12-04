import os
import shutil
import struct
import subprocess
import zlib

BUILD = "/tmp/opencode/custom-fw-build"
SRC_CHK = os.path.join(BUILD, "official.chk")
TREE_SRC = os.path.join(BUILD, "rootfs-exact")
TREE_DST = os.path.join(BUILD, "rootfs-custom")


def ntg(data):
    c0 = 0
    c1 = 0
    for b in data:
        c0 = (c0 + b) & 0xffffffff
        c1 = (c1 + c0) & 0xffffffff
    s = (c0 & 0xffff) + (c0 >> 16)
    c0 = ((s >> 16) + s) & 0xffff
    s = (c1 & 0xffff) + (c1 >> 16)
    c1 = ((s >> 16) + s) & 0xffff
    return (c1 << 16) | c0


def trx_crc(data):
    return (zlib.crc32(data[12:]) & 0xffffffff) ^ 0xffffffff


def parse_defaults(path):
    raw = open(path, "rb").read()
    count = struct.unpack("<I", raw[:4])[0]
    stores = raw[4]
    idx = list(raw[5:5 + count])
    pos = 5 + count
    vals = []
    for _ in range(stores):
        end = raw.index(b"\0", pos)
        vals.append(raw[pos:end].decode("utf-8", "replace"))
        pos = end + 1
    names = []
    for _ in range(count):
        end = raw.index(b"\0", pos)
        names.append(raw[pos:end].decode("utf-8", "replace"))
        pos = end + 1
    if pos != len(raw):
        raise RuntimeError("defaults.bin trailing bytes")
    return names, vals, idx


def write_defaults(path, names, vals, idx):
    out = bytearray()
    out += struct.pack("<I", len(names))
    out.append(len(vals))
    out += bytes(idx)
    for v in vals:
        out += v.encode("utf-8") + b"\0"
    for n in names:
        out += n.encode("utf-8") + b"\0"
    if max(idx) > 255:
        raise RuntimeError("too many unique values")
    open(path, "wb").write(bytes(out))


def set_default(names, vals, idx, key, value):
    if value not in vals:
        vals.append(value)
    value_idx = vals.index(value)
    if key in names:
        idx[names.index(key)] = value_idx
    else:
        names.append(key)
        idx.append(value_idx)


def main():
    official = open(SRC_CHK, "rb").read()
    hlen = struct.unpack(">I", official[4:8])[0]
    board = official[40:hlen]
    old_trx = official[hlen:]
    old_magic, old_len, old_crc, flags, version, o0, o1, o2 = struct.unpack("<IIIHHIII", old_trx[:28])
    if ntg(old_trx) != struct.unpack(">I", official[16:20])[0]:
        raise RuntimeError("official checksum mismatch")
    if trx_crc(old_trx) != old_crc:
        raise RuntimeError("official TRX crc mismatch")
    kernel = old_trx[o0:o1]

    if os.path.exists(TREE_DST):
        shutil.rmtree(TREE_DST)
    shutil.copytree(TREE_SRC, TREE_DST, symlinks=True)

    names, vals, idx = parse_defaults(os.path.join(TREE_DST, "etc/defaults.bin"))
    roundtrip = os.path.join(BUILD, "defaults-roundtrip.bin")
    write_defaults(roundtrip, names, vals, idx)
    if open(roundtrip, "rb").read() != open(os.path.join(TREE_DST, "etc/defaults.bin"), "rb").read():
        raise RuntimeError("defaults writer did not roundtrip")

    rc_startup = "sleep 5; for d in /tmp/mnt/*; do [ -x \"$d/etc/init.d/rc.unslung\" ] || continue; mkdir -p /opt; mount -o bind \"$d\" /opt 2>/dev/null || true; /opt/etc/init.d/rc.unslung start; break; done"
    set_default(names, vals, idx, "router_style_dark", "1")
    set_default(names, vals, idx, "router_name", "R7000P IAS")
    set_default(names, vals, idx, "lan_ipaddr", "192.168.1.1")
    set_default(names, vals, idx, "lan_netmask", "255.255.255.0")
    set_default(names, vals, idx, "lan_proto", "dhcp")
    set_default(names, vals, idx, "dnsmasq_enable", "1")
    set_default(names, vals, idx, "dhcp_start", "192.168.1.64")
    set_default(names, vals, idx, "dhcp_num", "190")
    set_default(names, vals, idx, "dhcp_lease", "1440")
    set_default(names, vals, idx, "wl_radio", "1")
    set_default(names, vals, idx, "wl0_radio", "1")
    set_default(names, vals, idx, "wl1_radio", "1")
    set_default(names, vals, idx, "wl2_radio", "1")
    set_default(names, vals, idx, "wl0_mode", "ap")
    set_default(names, vals, idx, "wl1_mode", "ap")
    set_default(names, vals, idx, "wl2_mode", "ap")
    set_default(names, vals, idx, "wl0_net_mode", "mixed")
    set_default(names, vals, idx, "wl1_net_mode", "mixed")
    set_default(names, vals, idx, "wl2_net_mode", "mixed")
    set_default(names, vals, idx, "wl0_ssid", "dd-wrt")
    set_default(names, vals, idx, "wl1_ssid", "dd-wrt")
    set_default(names, vals, idx, "usb_enable", "1")
    set_default(names, vals, idx, "usb_storage", "1")
    set_default(names, vals, idx, "usb_automnt", "1")
    set_default(names, vals, idx, "enable_jffs2", "1")
    set_default(names, vals, idx, "sshd_enable", "1")
    set_default(names, vals, idx, "boot_wait", "on")
    set_default(names, vals, idx, "rc_startup", rc_startup)
    write_defaults(os.path.join(TREE_DST, "etc/defaults.bin"), names, vals, idx)

    badge = "Project and packaging: @ImAthanasia\nNetgear R7000P custom DD-WRT image\n"
    open(os.path.join(TREE_DST, "etc/project-badge"), "w").write(badge)

    squashfs_path = os.path.join(BUILD, "custom.squashfs")
    subprocess.run([
        "mksquashfs", TREE_DST, squashfs_path,
        "-comp", "xz", "-b", "262144", "-noappend", "-all-root", "-no-xattrs", "-Xbcj", "arm"
    ], check=True, stdout=subprocess.DEVNULL)
    squash = open(squashfs_path, "rb").read()
    squash += b"\0" * ((-len(squash)) % 4)

    trx = bytearray()
    trx += struct.pack("<IIIHHIII", old_magic, 0, 0, flags, version, o0, o1, o2)
    trx += kernel
    trx += squash
    if len(trx) % 4:
        trx += b"\0" * (4 - len(trx) % 4)
    struct.pack_into("<I", trx, 4, len(trx))
    struct.pack_into("<I", trx, 8, trx_crc(bytes(trx)))

    chk_header = bytearray(official[:40])
    struct.pack_into(">I", chk_header, 16, ntg(bytes(trx)))
    struct.pack_into(">I", chk_header, 20, 0)
    struct.pack_into(">I", chk_header, 24, len(trx))
    struct.pack_into(">I", chk_header, 28, 0)
    struct.pack_into(">I", chk_header, 32, ntg(bytes(trx)))
    struct.pack_into(">I", chk_header, 36, 0)
    struct.pack_into(">I", chk_header, 36, ntg(bytes(chk_header) + board))
    custom_chk = bytes(chk_header) + board + bytes(trx)

    out_chk = os.path.join(BUILD, "r7000p-ddwrt-custom.chk")
    out_bin = os.path.join(BUILD, "r7000p-ddwrt-custom-webflash.bin")
    open(out_chk, "wb").write(custom_chk)
    open(out_bin, "wb").write(bytes(trx))

    names2, vals2, idx2 = parse_defaults(os.path.join(TREE_DST, "etc/defaults.bin"))
    d = {names2[i]: vals2[idx2[i]] for i in range(len(names2))}
    print("squashfs", len(squash), "trx", len(trx), "chk", len(custom_chk))
    print("defaults count", len(names2), "stores", len(vals2))
    for key in ["router_style_dark", "router_name", "lan_ipaddr", "lan_netmask", "lan_proto", "dnsmasq_enable", "dhcp_start", "dhcp_num", "dhcp_lease", "wl_radio", "wl0_radio", "wl1_radio", "wl0_mode", "wl1_mode", "wl0_net_mode", "wl1_net_mode", "wl0_ssid", "wl1_ssid", "usb_enable", "usb_storage", "usb_automnt", "enable_jffs2", "sshd_enable", "boot_wait", "rc_startup"]:
        print(key, "=", repr(d.get(key)))
    print("chk header", hex(ntg(bytes(trx))), hex(struct.unpack(">I", custom_chk[16:20])[0]))


if __name__ == "__main__":
    main()
