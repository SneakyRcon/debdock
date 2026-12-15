#!/usr/bin/env python3
"""Select the Linux/amd64 payload from the pinned upstream multiarch OCI archive."""
import json
import pathlib
import sys

layout = pathlib.Path(sys.argv[1])
expected_version = sys.argv[2]


def blob(descriptor):
    algorithm, digest = descriptor["digest"].split(":", 1)
    return json.loads((layout / "blobs" / algorithm / digest).read_text())


index_path = layout / "index.json"
index = json.loads(index_path.read_text())
entries = [
    entry
    for descriptor in index["manifests"]
    for entry in blob(descriptor)["manifests"]
    if entry.get("platform") == {"architecture": "amd64", "os": "linux"}
]
if len(entries) != 1:
    raise SystemExit("Expected exactly one linux/amd64 upstream image")
image = entries[0]
config = blob(blob(image)["config"])
if config["config"]["Labels"]["org.opencontainers.image.version"] != expected_version:
    raise SystemExit("Upstream image version does not match the lockfile")
image.setdefault("annotations", {})["org.opencontainers.image.ref.name"] = "amd64"
index["manifests"] = [image]
index_path.write_text(json.dumps(index) + "\n")
