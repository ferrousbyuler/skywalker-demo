# Credential setup

The rule: **credentials are never hardcoded, never pasted into chats or
prompts, and never committed.** Secrets are fetched at startup from a
secrets manager and exist only in the process environment.

## Pattern

1. Store each secret in a secrets manager (e.g. Akeyless, 1Password,
   Doppler, AWS Secrets Manager — the tool matters less than the pattern).
2. At startup, the workflow fetches what it needs and exports it into the
   environment of the process that needs it — nothing is written to disk in
   the repo.
3. Code reads secrets from the environment only, and fails loud at preflight
   if a required variable is missing. It never prints a secret value, not
   even in an error message.
4. `.env` files are gitignored as a backstop, not as the mechanism. If a
   secret ever lands in a file, treat it as compromised and rotate it.

## Example shape (no real secrets)

```bash
# Fetch at startup from your secrets manager; names only, values never shown.
export EXAMPLE_API_TOKEN="$(your-secrets-manager get example/api-token)"
python tools/preflight.py   # verifies presence, never prints values
```

## Rotation

- Rotate on a schedule and immediately on any suspected exposure.
- Rotation is a secrets-manager change plus a restart; no code change,
  because no value ever lived in the code.
- A secret scan runs before every commit (see `AGENT.md`); a hit blocks the
  commit until the secret is removed *and* rotated — removing it from the
  tree does not un-leak it.
