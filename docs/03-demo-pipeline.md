# 3. The demo pipeline

Step 3 of the learning path — see the [README](../README.md) for the full picture.

By the end of this page you'll have deployed and run your first job through a Databricks Asset Bundle.

---

## What's a bundle?

A Databricks Asset Bundle (`databricks.yml`) describes notebooks, jobs, and clusters as code. `databricks bundle deploy` uploads your notebooks and creates/updates the job; `databricks bundle run` triggers it — no manual clicking in the workspace UI.

---

## Step 1 — Find a cluster ID

This demo runs on an existing all-purpose cluster (simpler for a demo than spinning up a job cluster per run).

```bash
databricks clusters list
```

The cluster ID is workspace-specific, so it isn't hardcoded in `databricks.yml` — it's a [bundle variable](https://docs.databricks.com/dev-tools/bundles/settings.html#variables) read from your environment instead:

```bash
cp .env.example .env
# edit .env and set BUNDLE_VAR_cluster_id to the ID you copied
export $(grep -v '^#' .env | xargs)
```

---

## Step 2 — Validate the bundle

```bash
databricks bundle validate
```

Checks that `databricks.yml` is well-formed, that `BUNDLE_VAR_cluster_id` is set, and that the CLI can reach your workspace. Fix any errors here before deploying.

---

## Step 3 — Deploy

```bash
databricks bundle deploy
```

Uploads `notebooks/sample_notebook.py` to `/Workspace/Projects/databricks-claude-demo/dev` and creates the job **"Claude Demo — Sample Notebook"**.

> 💡 **Try asking Claude Code:**
> `Run "databricks bundle deploy" and tell me if it succeeded`

---

## Step 4 — Run it

```bash
databricks bundle run sample_job
```

The CLI prints a link to the run — open it to watch the notebook execute in the Databricks UI.

---

## Cleaning up

```bash
databricks bundle destroy
```

Removes the uploaded files and deletes the job from your workspace. Useful while you're experimenting — nothing is lost, since redeploying just re-runs the steps above.

---

## Next

With the plumbing proven, the next commits build out the real pipeline: a Bronze → Silver → Gold job for e-commerce orders, added here incrementally.
