# MediaMTX

DebDock mirrors the official amd64 Debian package from [MediaMTX Releases](https://github.com/bluenviron/mediamtx/releases), preserving the original package bytes and version.

```sh
sudo apt install mediamtx
```

The daily workflow compares the latest stable upstream release with the signed
DebDock index. The download must match the release asset's SHA-256 digest and
expected package name, version and architecture. Debian Sid dependency
resolution is checked before publishing.

MediaMTX runs natively under systemd; see the [upstream installation
guide](https://mediamtx.org/docs/kickoff/install) for configuration. MediaMTX
is distributed under its [upstream MIT license](LICENSE).
