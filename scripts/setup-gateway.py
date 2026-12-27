#!/usr/bin/env python3
"""Connect OpenRouter to the local gateway and create ORKESTR's model combos.
Usage:  ./scripts/gateway.sh start
        read -s OPENROUTER_API_KEY && export OPENROUTER_API_KEY
        python3 -I scripts/setup-gateway.py
The key is sent only to the local gateway, which stores it encrypted."""
import http.cookiejar, json, os, pathlib, sys, urllib.error, urllib.request
ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / ".local/omniroute"
BASE = f"http://127.0.0.1:{os.environ.get('OMNIROUTE_PORT', '20128')}"
PRIMARY, SECONDARY, FALLBACK = ("openrouter/qwen/qwen3-coder-next", "openrouter/qwen/qwen3-coder-30b-a3b-instruct",
                                "openrouter/deepseek/deepseek-v4.1-flash")
COMBOS = {"orkestr-code": [PRIMARY, SECONDARY, FALLBACK], "orkestr-secondary": [SECONDARY], "orkestr-fallback": [FALLBACK]}
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))

def call(path, body=None):
    req = urllib.request.Request(BASE + path, data=None if body is None else json.dumps(body).encode(),
                                 headers={"content-type": "application/json", "origin": BASE})
    try:
        with opener.open(req, timeout=60) as r: return r.status, json.loads(r.read() or "{}")
    except urllib.error.HTTPError as e:
        return e.code, {"error": e.read().decode()[:300]}

def main():
    key = os.environ.get("OPENROUTER_API_KEY") or sys.exit("Set OPENROUTER_API_KEY first (see the usage note).")
    secrets = dict(l.split("=", 1) for l in (DATA / "secrets.env").read_text().splitlines() if "=" in l)
    s, _ = call("/api/auth/login", {"password": secrets["INITIAL_PASSWORD"]})
    if s != 200: sys.exit(f"gateway login failed: {s}")
    _, have = call("/api/providers")
    if not any(c.get("provider") == "openrouter" for c in have.get("connections", [])):
        s, r = call("/api/providers", {"provider": "openrouter", "apiKey": key, "name": "openrouter"})
        if s >= 300: sys.exit(f"adding OpenRouter failed: {s} {r}")
    _, combos = call("/api/combos"); names = {c["name"] for c in combos.get("combos", [])}
    for name, models in COMBOS.items():
        if name not in names:
            s, r = call("/api/combos", {"name": name, "strategy": "priority", "models": models})
            if s >= 300: sys.exit(f"creating {name} failed: {s} {r}")
    client = DATA / "client.key"
    if not client.exists():
        s, r = call("/api/keys", {"name": "opencode"})
        if s >= 300 or not r.get("key"): sys.exit(f"creating client key failed: {s}")
        client.touch(mode=0o600); client.write_text(r["key"])
    print("gateway configured: " + ", ".join(COMBOS))

if __name__ == "__main__":
    main()
