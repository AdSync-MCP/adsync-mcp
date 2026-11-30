"""Publish server.json to the official MCP Registry with HTTP domain auth for getadsync.com.

Usage: MCP_REGISTRY_KEY=~/.config/adsync/mcp-registry-ed25519.pem python3 scripts/publish.py
The key is the Ed25519 private key whose public half is served at
https://getadsync.com/.well-known/mcp-registry-auth. Never commit it.
Bump "version" in server.json before every republish.
"""
from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

from cryptography.hazmat.primitives.serialization import load_pem_private_key

REGISTRY = "https://registry.modelcontextprotocol.io"
DOMAIN = "getadsync.com"


def post(path: str, body: dict, token: str | None = None) -> dict:
    req = urllib.request.Request(REGISTRY + path, json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/json", "Accept": "application/json"})
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"{path} failed: {e.code} {e.read().decode()}")


def main() -> None:
    key = load_pem_private_key(Path(os.path.expanduser(os.environ["MCP_REGISTRY_KEY"])).read_bytes(), None)
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    token = post("/v0/auth/http", {"domain": DOMAIN, "timestamp": timestamp,
                                   "signed_timestamp": key.sign(timestamp.encode()).hex()})["registry_token"]
    server = json.loads((Path(__file__).parent.parent / "server.json").read_text())
    result = post("/v0/publish", server, token)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
