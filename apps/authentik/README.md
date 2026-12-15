# Authentik on Debian Sid (amd64)

These unofficial installer packages do **not** contain the Authentik runtime.
During configuration each package fetches its pinned asset directly from
Authentik's official GitHub release, and requires a SHA-256 match before
unpacking or replacing runtime files. Internet access is required when
installing or upgrading. No Docker or Podman daemon is required.

- `authentik-server` installs the server and worker systemd units.
- `authentik-ldap` installs the optional standalone LDAP outpost unit.

Keep their upstream versions matched. Configure the external PostgreSQL
connection and persistent Authentik secret in `/etc/authentik/core.env`
using `/usr/share/doc/authentik-server/core.env.example`. Then enable the
server and worker units. For the LDAP outpost use
`/usr/share/doc/authentik-ldap/ldap.env.example` and provide an outpost token.

Back up the DB and data before upgrades. Packages do not start services.
Upgrades stop existing units; restart them explicitly when configuration
and package upgrades are complete. Keep debdock off unattended upgrades
for these packages unless you have an explicit service migration plan.

[Authentik documentation](https://docs.goauthentik.io/) ·
[Upstream licensing](https://github.com/goauthentik/authentik/blob/main/LICENSE)
