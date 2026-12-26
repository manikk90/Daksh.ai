#!/usr/bin/env bash
# Pinned offline evaluation dependency, not an agent runtime or production service.
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
version=v0.42.9
case "$(uname -s):$(uname -m)" in
  Linux:x86_64) asset=waza-linux-amd64; digest=e632e78186c0df221d7da49cffe993ebf89250d93ee65ba6661542c12fc5c737 ;;
  Linux:aarch64|Linux:arm64) asset=waza-linux-arm64; digest=567d6febac49b2acd2d847fd2900f5dd2ae91d81b1003b45d84c91bb3b7deaab ;;
  Darwin:x86_64) asset=waza-darwin-amd64; digest=17007fbf145bf1a5ea1bcb453a200ef696d73e8a861bbca1c0e57f13894093cd ;;
  Darwin:arm64) asset=waza-darwin-arm64; digest=9a7e23623069e64a1fbb84cbd4a0610d2d146a40ae9ca21561e1bac700482d1f ;;
  *) echo "Unsupported platform; use upstream release instructions." >&2; exit 2 ;;
esac
dest="$root/.waza-bin"
mkdir -p "$dest"
verify() {
  if command -v sha256sum >/dev/null; then printf '%s  %s\n' "$digest" "$1" | sha256sum -c -
  else printf '%s  %s\n' "$digest" "$1" | shasum -a 256 -c -
  fi
}
if [[ -f "$dest/waza" ]] && verify "$dest/waza"; then
  chmod u+x "$dest/waza"
else
  tmp="$(mktemp "$dest/.waza.XXXXXX")"
  trap 'rm -f "$tmp"' EXIT
  curl --fail --location --silent --show-error --max-time 300 "https://github.com/microsoft/waza/releases/download/$version/$asset" -o "$tmp"
  verify "$tmp"
  chmod u+x "$tmp"
  mv "$tmp" "$dest/waza"
fi
"$dest/waza" --no-update-check --no-telemetry --version
