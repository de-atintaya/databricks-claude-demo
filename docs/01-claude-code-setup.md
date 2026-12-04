# 1. Set up Claude Code

Step 1 of the learning path — see the [README](../README.md) for the full picture.

By the end you'll have Claude Code installed, logged in, and running in VS Code.

---

## What is Claude Code?

A command-line coding agent from Anthropic. Run it in a terminal, describe what you want in plain English, and it reads files, edits code, and runs commands.

In this demo it drives every later step.

---

## Step 1 — Create an Anthropic Console account

Claude Code bills per use through the Anthropic Console.

1. Sign up at [console.anthropic.com](https://console.anthropic.com).
2. Go to **Settings → Billing** and add credits (or a card).

> **Already have a Claude Pro or Max plan?** (Not common for this course.) You can pick "Claude account" at login in Step 3 instead. No Console account needed.

---

## Step 2 — Install Claude Code

**macOS / Linux / WSL**

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

**Windows (PowerShell)**

```powershell
irm https://claude.ai/install.ps1 | iex
```

**Or with npm** (needs Node.js 18+)

```bash
npm install -g @anthropic-ai/claude-code
```

Check it worked:

```bash
claude --version
```

---

## Step 3 — Log in

```bash
claude
```

1. Choose **Anthropic Console account**.
2. Log in in the browser that opens and approve access.

Type `/exit` to leave for now.

> **Advanced (CI, scripts):** instead of logging in, you can create a key under **Settings → API Keys** and run `export ANTHROPIC_API_KEY="sk-ant-..."`. This overrides the login key.

---

## Step 4 — Connect to VS Code

1. Open Extensions (`Cmd/Ctrl+Shift+X`).
2. Install **Claude Code** (by Anthropic).
3. Open this repo: `File → Open Folder...`.
4. Open the terminal (`` Ctrl+` ``) and run `claude`.

Edits now show up as diffs in the editor.

---

## Step 5 — Verify

In the repo root, run `claude` and ask:

> 💡 **Try asking Claude Code:**
> `What files are in this repo, and what does the README say this project is for?`

A sensible answer means you're set.

---

## Next step

Continue to [2. Databricks setup & secrets](02-databricks-setup.md).
