# Lichess

- `custom.lichess` connects Muse to Lichess through its REST API. It authenticates with the registered `api_key` credential and calls only `lichess.org`.

- The helper is `~/workspace/custom-connectors/custom.lichess/bin/lichess.py`. It is read-only.

- The user's Lichess username is `sp4mfilter`, verified 23 December 2026.

## Connect

- The connection was registered with `credentials.request_api_access` and these details. Reuse them to reconnect:

```json
{
  "provider": "lichess",
  "auth_scheme": "api_key",
  "placement": "bearer_header",
  "api_hosts": ["lichess.org"]
}
```

- Prove access with a harmless read:

```text
python3 ~/workspace/custom-connectors/custom.lichess/bin/lichess.py me
```

## Credentials

- The registered connection holds the credential. Helpers import `/opt/muse/skills/custom-connector-setup/bin/dynamic_credentials.py`, which returns an `hsurr:` surrogate and places it where the provider reads the key. Muse swaps in the real credential only on an approved request to a registered host.

- Never put a key, token, password or cookie in this doc, a helper, a command argument, an environment variable or a log. Never ask the user to paste one in chat.

- Keep redirects disabled on authenticated requests.

- On a 401 or 403, check the request first. Confirm that the helper attached the credential, that the host is registered and that the placement and scopes match.

- Only when a request that carried the credential is still rejected, call `credentials.request_api_access` with the details above and `"reconnect": true`.

## Read profile

- Read a public profile with ratings and game counts. This reads only.

```text
python3 ~/workspace/custom-connectors/custom.lichess/bin/lichess.py profile sp4mfilter
```

- Read the authenticated account. Verified 23 December 2026, returned sp4mfilter with ratings.

```text
python3 ~/workspace/custom-connectors/custom.lichess/bin/lichess.py me
```

## Read games and challenges

- Read ongoing games, incoming challenges and the daily puzzle. These read only. Ongoing and challenges are untested as of 23 December 2026.

```text
python3 ~/workspace/custom-connectors/custom.lichess/bin/lichess.py ongoing
python3 ~/workspace/custom-connectors/custom.lichess/bin/lichess.py challenges
python3 ~/workspace/custom-connectors/custom.lichess/bin/lichess.py puzzle
```

## Recover from errors

- A 429 means rate limited. Stop and retry later, do not loop.

- After a failed or timed-out change, check the current state with a read before trying again, because the first request may have completed.

## Limits

- This connector is read-only. It cannot make moves, accept challenges or send messages, and Muse must not do those without the user's explicit instruction in any case.

## Related skills

- Use `muse.skill_search` to find other skills and `muse.connector_search` to find other connectors.
