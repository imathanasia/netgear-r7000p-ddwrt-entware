# Screenshot sanitisation

All published screenshots were checked with OCR before they were added to this repository. The check looked for MAC addresses, LAN addresses, filesystem UUIDs and hostnames. Files that only showed a login form were left out.

## Included

| File | Content |
|---|---|
| `images/title.png` | Title image based on the DD-WRT setup page |
| `images/collage.png` | Four service screenshots combined into one image |
| `images/ddwrt-dark.png` | Dark DD-WRT interface |
| `images/ddwrt-services.png` | Services page with the available feature toggles |
| `images/ddwrt-usb.png` | USB page with the `Optware` partition mounted at `/opt` |
| `images/ddwrt-wireless-off.png` | Wireless page with network mode set to disabled |
| `images/adguard-dashboard.png` | AdGuard Home dashboard with filtered queries |
| `images/adguard-query-log.png` | AdGuard query log with blocked domains |
| `images/transmission-web.png` | Transmission web interface |

## Removed or redacted

- The wireless page had a hardware address in its interface header. A black bar covers that line.
- The AdGuard dashboard and query log showed a client address. Those words are covered.
- The USB page showed a filesystem UUID. That word is covered.
- FileBrowser login screenshots were not published. They showed a login form and no useful service state.

## OCR result

After redaction, every published PNG was passed through OCR again. No MAC address, LAN address, filesystem UUID or lab hostname was detected. The title image and collage were checked the same way.

If you add a screenshot later, run the same check. Do not publish a page that shows an address, a serial number, a token or a saved password.
