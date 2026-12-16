# Nexterm

DebDock mirrors the official amd64 server, engine and CLI packages from
[Nexterm Releases](https://github.com/gnmyt/Nexterm/releases), without modifying
their contents or version numbers. The upstream release may be labeled BETA.
The separately named desktop connector is not part of this mirror.

```sh
sudo apt install nexterm-server nexterm-engine
# Optional management CLI:
sudo apt install nexterm-cli
```

The daily job checks the signed DebDock index before fetching packages. Each
download must match the SHA-256 digest GitHub gives for its upstream release
asset and the expected Debian package, version and architecture. The packages
must resolve together on Debian Sid before the signed index is updated.

Nexterm is distributed under its [upstream MIT license](LICENSE).
