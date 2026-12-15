# DebDock

Unofficial Debian packages for Seerr and Authentik on amd64. Releases serve both
the signed APT index and the versioned packages; GitHub Pages is not used.

Install the public key after verifying its fingerprint against a trusted copy:

```sh
sudo install -d -m 0755 /etc/apt/keyrings
sudo install -m 0644 keys/debdock.asc /etc/apt/keyrings/debdock.asc
sudo install -m 0644 debdock.sources /etc/apt/sources.list.d/debdock.sources
sudo apt update
sudo apt install seerr
```

The Seerr workflow checks upstream daily, builds new versions, and smoke-tests
them on Debian Sid before putting bytes in a versioned release. Only an index
release is marked Latest. The shared index preserves the other apps when an
app updates. Its signature covers the package index, which records each
package's size and hashes. Package versions are never overwritten.
If APT catches the index moving between release assets, retry `apt update`.

Maintainers: set `APT_SIGNING_KEY` to the private key for the committed public
key. Increment the revision in `apps/seerr/packaging/revisions` when repackaging
the same upstream version. The Authentik workflow publishes installer packages only; see [its setup and upgrade notes](apps/authentik/README.md).

Signing-key fingerprint: `09A4F0C97C6B9E564B825E9A1DD2C5CBB4C6B9A5`.

Only the current verified APT index release is retained. The next index is
published and tested before superseded indexes are removed. Cleanup does not
remove versioned package releases.
