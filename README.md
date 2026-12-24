# DebDock

Unofficial Debian packages for Seerr, Authentik, Nexterm, Artifact Keeper and MediaMTX on amd64. The signed APT index is served from the `apt` branch. Versioned packages stay
on GitHub Releases. GitHub Pages is not used.

Install the public key after verifying its fingerprint against a trusted copy:

```sh
sudo install -d -m 0755 /etc/apt/keyrings
sudo install -m 0644 keys/debdock.asc /etc/apt/keyrings/debdock.asc
sudo install -m 0644 debdock.sources /etc/apt/sources.list.d/debdock.sources
sudo apt update
sudo apt install seerr
```

The Seerr workflow checks upstream daily, builds new versions, and smoke-tests
them on Debian Sid before putting bytes in a versioned release. Each workflow
then commits the shared signed index to `apt`, keeping the other apps
unchanged. Package versions are never overwritten. The index is fetched by its signed hash so cached metadata and a new commit can coexist.

If you used the old Releases-only feed, replace your existing
`debdock.sources` with the file here and run `sudo apt update`. The signing
key is unchanged.

Maintainers: set `APT_SIGNING_KEY` to the private key for the committed public
key. Increment the revision in `apps/seerr/packaging/revisions` when repackaging
the same upstream version. The Authentik workflow publishes installer packages only; see [its setup and upgrade notes](apps/authentik/README.md).

The [Nexterm workflow](apps/nexterm/README.md) mirrors upstream amd64 server,
engine and CLI packages daily without rebuilding them.

The [Artifact Keeper workflow](apps/artifact-keeper/README.md) checks the
backend and web UI independently and tests native packages on Debian Sid.

The [MediaMTX workflow](apps/mediamtx/README.md) mirrors upstream amd64
Debian packages daily, without modifying their contents.

Signing-key fingerprint: `09A4F0C97C6B9E564B825E9A1DD2C5CBB4C6B9A5`.
