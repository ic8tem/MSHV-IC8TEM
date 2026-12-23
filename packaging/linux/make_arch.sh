#!/usr/bin/env bash
# Arch Linux / Manjaro / EndeavourOS / Arch Linux ARM package (.pkg.tar.zst) from the .deb of the same architecture (same files).
# Built with makepkg in the archlinux Docker container (the files are already compiled: the container's architecture
# does not matter). Install with: sudo pacman -U mshv-ic8tem-<version>-1-<arch>.pkg.tar.zst
# usage: make_arch.sh <outdir> <x86_64|aarch64> <file.deb>
set -euo pipefail
OUT="$1"; ARCH="$2"; DEB="$3"; V="${MSHV_VERSION:-0.0}"
PV="${V//-/_}"
W="$(mktemp -d)"
mkdir -p "$W/root" "$OUT"
dpkg-deb -x "$DEB" "$W/root"
printf '%s' "mshv-ic8tem-{VU}-1-$ARCH.pkg.tar.zst" > "$W/root/opt/mshv-ic8tem/mshv-package.txt"   # for the updater
cat > "$W/PKGBUILD" <<EOP
pkgname=mshv-ic8tem
pkgver=${PV}
pkgrel=1
pkgdesc="MSHV-IC8TEM - weak signal digital modes for amateur radio (modified MSHV 2.76.7 by LZ2HV)"
arch=('${ARCH}')
url="https://github.com/ic8tem/MSHV-IC8TEM"
license=('GPL3')
depends=('qt5-base' 'qt5-websockets' 'alsa-lib' 'libpulse' 'fftw')
options=('!strip' '!debug')
package() {
  cp -a "\$startdir/root/." "\$pkgdir/"
}
EOP
docker run --rm --platform linux/amd64 -v "$W:/w" archlinux:base-devel bash -c "
  set -e
  sed -i 's/^CARCH=.*/CARCH=\"${ARCH}\"/' /etc/makepkg.conf
  useradd -m b && chown -R b /w
  su b -c 'cd /w && makepkg --nodeps --skipinteg -f'
  chmod -R a+rwX /w
"
cp "$W"/mshv-ic8tem-*.pkg.tar.zst "$OUT/"
ls -la "$OUT"/mshv-ic8tem-*.pkg.tar.zst
