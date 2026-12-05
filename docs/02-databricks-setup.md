# 2. Databricks setup & secrets

Step 2 of the learning path — see the [README](../README.md) for the full picture.

By the end you'll have the Databricks CLI installed and connected to your workspace, ready to deploy the demo pipeline.

---

## Step 1 — Get a Databricks workspace

You need a workspace and its URL, e.g. `https://adb-1234567890123456.7.azuredatabricks.net`.

- No workspace yet? In the [Azure Portal](https://portal.azure.com), search for **Azure Databricks** and click **Create**.
- Already have one? Copy the URL from your browser's address bar after logging in — everything up to `.net`.

---

## Step 2 — Install the Databricks CLI

**macOS**

```bash
brew tap databricks/tap
brew install databricks
```

**Windows (PowerShell)**

```powershell
winget install Databricks.DatabricksCLI
```

**Linux / WSL**

```bash
curl -fsSL https://raw.githubusercontent.com/databricks/setup-cli/main/install.sh | sh
```

Check it worked — this should print `1.x.x` or higher:

```bash
databricks --version
```

> **Note**: the next step uses **Databricks Asset Bundles**, which only work on CLI v1.0+. If you see `0.1x.x`, you have the legacy CLI — reinstall with the commands above.

---

## Step 3 — Generate a personal access token

1. In your Databricks workspace, go to **Settings → Developer → Access Tokens**.
2. Click **Generate new token**, set an expiry, and copy it — it's shown only once.

---

## Step 4 — Log in

```bash
databricks configure --token
```

1. Paste your workspace URL when prompted for **Host**.
2. Paste the token you just generated when prompted for **Token**.

This writes a profile to `~/.databrickscfg` for you automatically — see [docs/databrickscfg.example](databrickscfg.example) for what that file looks like under the hood. You never need to edit it by hand for this method.

Check it worked:

```bash
databricks current-user me
```

You should see your username and email back.

> 💡 **Try asking Claude Code:**
> `Run "databricks current-user me" and tell me if my CLI is set up correctly`

Want browser-based login instead, or a Service Principal for CI/CD? See [Other ways to authenticate](02a-other-auth-methods.md).

---

## Keep secrets out of the repo

Your profile lives in `~/.databrickscfg`, outside this repo. Never copy tokens, passwords, or secrets into files here, and never commit them.

---

## Next step

Continue to [3. The demo pipeline](03-demo-pipeline.md).
