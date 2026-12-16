# Authentik on Debian Sid (amd64)

Install **one** package, `authentik-server`. It provides these systemd units:

- `authentik-server` and `authentik-worker`
- `authentik-ldap`, `authentik-proxy`, and `authentik-radius` (optional)

This unofficial installer downloads SHA-256-pinned runtime assets from the
official Authentik release, not from DebDock. No Docker or Podman is installed.
Configure PostgreSQL and the persistent application secret in
`/etc/authentik/core.env`; examples are under `/usr/share/doc/authentik-server/`.
Give each standalone outpost an individually configured provider and token in
`/etc/authentik/{ldap,proxy,radius}.env`. These units are not enabled by default,
and their listeners default to loopback. The server's embedded proxy remains
available independently of the standalone proxy unit.

## Upgrades

Keep this package off unattended upgrades. Back up PostgreSQL and
`/etc/authentik` and `/var/lib/authentik` before an upgrade, and follow
[upstream's supported upgrade sequence](https://docs.goauthentik.io/install-config/upgrade/).
Allow at least 2500 MiB of free space under `/opt/authentik`. A package
upgrading from revision 3 or newer checks downloads and stages the complete
new runtime before stopping its existing units. Configuration and data stay
outside the runtime; the previous runtime is retained under
`/opt/authentik/versions/` for recovery. A code rollback alone is not safe if
the database schema has changed.

When migrating from an older package, pre-stage **before** handing over to
APT, because the old package stops its services before the new pre-install
script runs. Run these commands as root, using the exact candidate .deb. Stop on any error:

```sh
set -e
deb=/absolute/path/to/authentik-server_VERSION_amd64.deb
tmp=$(mktemp -d)
dpkg-deb --control "$deb" "$tmp"
"$tmp/preinst" stage-only
rm -r "$tmp"
apt install "$deb"
systemctl start authentik-server authentik-worker
```

Install any missing Pre-Depends before pre-staging (notably `umoci`). If the separate
`authentik-ldap` package was installed, APT removes it as part of this
transition, retaining `/etc/authentik/ldap.env`. Re-enable that unit if you were
using it. Start only configured outposts. Verify sign-in before deleting
rollback backups; older inactive runtime directories can then be removed.
