#!/usr/bin/env python3
"""Lichess API helper. Read-only commands; token via secure surrogate."""
import json, sys, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

BASE = "https://lichess.org"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")

def get(path, auth=False):
    req = urllib.request.Request(BASE + path, headers={"Accept": "application/json", "User-Agent": "Muse personal agent"})
    if auth:
        add_surrogate_to_request(req, "custom.lichess", allowed_hosts=["lichess.org"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
        return read_json_response(r)

def main():
    if len(sys.argv) < 2:
        print(__doc__); return 2
    cmd = sys.argv[1]
    arg = sys.argv[2] if len(sys.argv) > 2 else "sp4mfilter"
    try:
        if cmd == "profile":
            data = get(f"/api/user/{arg}")
        elif cmd == "games":
            data = get(f"/api/user/{arg}/current-game")
        elif cmd == "me":
            data = get("/api/account", auth=True)
        elif cmd == "ongoing":
            data = get("/api/account/playing", auth=True)
        elif cmd == "challenges":
            data = get("/api/challenge", auth=True)
        elif cmd == "puzzle":
            data = get("/api/puzzle/daily")
        else:
            print(f"unknown command: {cmd}"); return 2
    except Exception as e:
        print(json.dumps({"error": str(e)})); return 1
    print(json.dumps(data, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
