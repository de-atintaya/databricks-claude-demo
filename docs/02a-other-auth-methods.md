# Other ways to authenticate

This is a reference page for [2. Databricks setup & secrets](02-databricks-setup.md), which uses a personal access token (PAT) via `databricks configure --token` as the default. Use one of these instead if it fits your situation better.

See [docs/databrickscfg.example](databrickscfg.example) for what each method's `~/.databrickscfg` profile looks like.

---

## OAuth browser login (interactive, no token to copy/paste)

```bash
databricks auth login --host https://<your-workspace-url>
```

Press Enter to accept the default profile name, then approve access in the browser window that opens. The CLI manages the profile for you — and unlike a PAT, the token itself is short-lived and stored in your OS keychain, not in `.databrickscfg`.

---

## Service Principal (for CI/CD and scheduled jobs)

A service principal is a non-human identity — the right choice once this moves beyond your own laptop into automation.

> **Requires a Premium plan or above.** Generating a service principal secret is a paid-tier feature.

1. In Databricks, go to **Settings → Identity and access → Service principals**.
2. Click **Add service principal** (or use an existing one).
3. Open it, go to the **Secrets** tab, and click **Generate secret**.
4. Copy the **Client ID** and the generated **secret** — the secret is shown only once.
5. Grant the service principal **Can Manage** permission on the workspace path it will deploy to.

Unlike a PAT, this one isn't auto-written for you — add it to `~/.databrickscfg` by hand:

```ini
[service-principal]
host          = https://<your-workspace-url>
client_id     = <service-principal-client-id>
client_secret = <generated-secret>
```

Then use it with `databricks bundle deploy --profile service-principal` (or whatever profile name you chose).

---

## Notes

- Give each profile a unique name in `~/.databrickscfg` and select it with `--profile <name>` — don't put two profiles under `[DEFAULT]`.
- Never paste a secret or token into a file in this repo — `~/.databrickscfg` lives outside the repo for exactly this reason.
