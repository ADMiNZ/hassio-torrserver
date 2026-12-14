# TorrServer VME for Home Assistant

Home Assistant app built from [ADMiNZ/TorrServer](https://github.com/ADMiNZ/TorrServer/tree/matrix-152-vme), based on MatriX.152.

## Install

Add `https://github.com/ADMiNZ/hassio-torrserver` to the Home Assistant app store repositories and install **TorrServer VME**.

Supports amd64 and aarch64. The app builds its small runtime image locally and downloads a SHA-256 verified Linux binary from **ADMiNZ/TorrServer**, release `MatriX.152.VME.HA.1`.

## Changes

- No built-in website denylist: all original Referer/Origin domain restrictions have been removed from the server source.
- Other WAF protections and authentication remain available. User-configured restrictions are not silently removed.
- The web interface and HA ingress/M3U customizations from aatrubilin/hassio-torrserver are included.
- Update this app through Home Assistant. Installing an upstream app instead may restore upstream restrictions.

The Android client is maintained separately at [ADMiNZ/TorrServe](https://github.com/ADMiNZ/TorrServe). Home Assistant uses the included browser interface; no Android APK is needed here.

## Build and publish

`./build-release.sh` builds both Linux binaries with Docker, then writes `torrserver/checksums.txt`. The build uses the pinned server commit `affc5e1ff8d89b87c6a827e4e50e0f98661159f4` and runs the WAF test suite. Web source is built with Node 20; server binaries use Go 1.27.1, CGO disabled and the `nosqlite` build tag, matching the VME portable build approach.

Upload the resulting binaries and checksums to the `MatriX.152.VME.HA.1` release in **ADMiNZ/TorrServer** before publishing this app version. Review and commit the checksums; do not overwrite existing release binaries.

## Migrate from another repository

Back up the old app. Stop it before starting this app on the same port. Copy its app configuration directory into this app's configuration directory while both apps are stopped, and copy its Home Assistant options. Keep the old app stopped until verification completes. The default HTTP port is 8090.

## Automation

Inherited GitHub Actions are disabled in this fork: they target upstream binaries. Releases are built using `build-release.sh`, verified with `verify-runtime.py`, and published manually.

## Attribution

Based on [aatrubilin/hassio-torrserver](https://github.com/aatrubilin/hassio-torrserver) and [YouROK/TorrServer](https://github.com/YouROK/TorrServer). Original licenses and notices are retained.
