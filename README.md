# Lichess connector for Muse

A read-only [Lichess](https://lichess.org) connector for Muse, Christian Schladetsch's personal agent. It lets the agent check a Lichess profile, ongoing games, incoming challenges and the daily puzzle. It cannot make moves, accept challenges or send messages.

## Anatomy

A custom connector has four parts:

1. **The credential, kept away from the agent.** You create a Lichess API token and paste it into a secure entry page. It goes into encrypted storage. The agent never sees it, it is never in a file or chat, and it is only attached to requests going to `lichess.org` over HTTPS.
2. **A small helper program.** `bin/lichess.py` is a thin Python wrapper over `https://lichess.org/api`. Each command builds one request, asks the credential system to attach the token as a bearer header, and prints JSON. Redirects are disabled on authenticated calls, so a token cannot be bounced somewhere else.
3. **A doc that teaches the agent.** `CONNECTOR.md` describes each command, what it returns, and the safety rules: read-only, respect rate limits, back off on a 429, never ask for a token in chat.
4. **Verification.** The first call is a harmless read of your own account (`me`) to prove the token works before claiming it is connected.

## Commands

```text
python3 bin/lichess.py profile <username>   # public profile, ratings, game counts
python3 bin/lichess.py me                   # authenticated account (needs token)
python3 bin/lichess.py ongoing              # your current games (needs token)
python3 bin/lichess.py challenges           # incoming challenges (needs token)
python3 bin/lichess.py puzzle               # daily puzzle
```

## Getting a token

The Lichess app does not offer API tokens; use the website. Logged in, go to [lichess.org/account/oauth/token](https://lichess.org/account/oauth/token), create a new token, and tick only the read scopes you are comfortable with. Lichess shows the token once.

Enter it through Muse's secure entry page. **Never paste a token in chat** — if you do, treat it as exposed: delete it on Lichess and create a fresh one.

## Read-only by design

The helper has no commands that change anything, even if the token itself has write scopes. A read-only token is still the safer choice.

## Caveat: Muse-specific auth

`bin/lichess.py` imports `dynamic_credentials` from Muse's custom-connector setup. That module returns a surrogate credential which Muse swaps for the real token only on an approved request to a registered host. Outside Muse the helper will not run as-is; adapt the auth to read a token from your own secret store and set `Authorization: Bearer <token>` yourself. The Lichess API calls themselves are plain HTTPS and need no other changes.
