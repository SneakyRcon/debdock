# Artifact Keeper on Debian Sid (amd64)

Install `artifact-keeper` for the registry API, or `artifact-keeper-web` for
both the registry and UI. These are native systemd services. The registry uses
the upstream GitHub release binary; the UI uses the standalone app files from
the independently released upstream web image with Sid's Node.js. Docker is
used for extracting web build files in CI only, not installed on the server.

For web v1.12.2, DebDock instead builds the tagged source with a targeted
Next.js update from 16.4.3 to 16.4.5 (see the
[upstream advisory](https://github.com/advisories/GHSA-pc58-hwjq-p385)).
The packaging check rejects known-affected Next.js versions in future images.

1. Provision PostgreSQL with an application user and a database it owns
   (upstream Compose uses PostgreSQL 18). The backend runs schema migrations
   on startup, including the `pg_trgm` extension.
2. Run `install -D -m 0600 /usr/share/doc/artifact-keeper/backend.env.example /etc/artifact-keeper/backend.env`.
   Edit it for your PostgreSQL URL and generate its JWT secret with
   `openssl rand -base64 48`. Keep the credentials root-only.
3. Run `systemctl enable --now artifact-keeper`, then, if installed,
   `systemctl enable --now artifact-keeper-web`. Setup credentials are generated
   by the backend on first boot and stored in
   `/var/lib/artifact-keeper/storage/admin.password` until rotated. The package
   never overwrites your environment files or removes application state.

By default, the backend listens on 127.0.0.1:8080 and the web UI on
127.0.0.1:3000. Put them behind your normal HTTPS reverse proxy. Route
registry/package URLs to the backend and everything else to the UI; use the
[upstream Caddy backend route list](https://github.com/artifact-keeper/artifact-keeper/blob/main/docker/Caddyfile)
as the reference for path matching, especially `/v2` and native format
prefixes. For TLS-fronted UI configuration, see
`/usr/share/doc/artifact-keeper-web/web.env.example`.

PostgreSQL and optional external services (OpenSearch, scanner adapters,
Dependency-Track) are not deployed by these packages. The existing Docker
installation and database are not modified; moving their data is a separate
migration. Back up PostgreSQL and the state directory before upgrades.
