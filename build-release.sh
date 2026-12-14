#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p release
docker build -t torrserver-vme-binaries:152-ha1 torrserver/.build
container=$(docker create torrserver-vme-binaries:152-ha1 /unused)
trap 'docker rm "$container" >/dev/null' EXIT
docker cp "$container:/TorrServer-linux-amd64" release/
docker cp "$container:/TorrServer-linux-arm64" release/
(cd release && shasum -a 256 TorrServer-linux-*) > torrserver/checksums.txt
cp torrserver/checksums.txt release/SHA256SUMS
