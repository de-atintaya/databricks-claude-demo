# databricks-claude-demo

A hands-on, from-zero walkthrough of using **Claude Code** to build and operate a **Databricks** data pipeline — from installing Claude Code to deploying a Bronze → Silver → Gold job with retries, alerts, and data quality gates.

Each step below is its own commit, so you can follow the project's history to see exactly what was added (and why) at each stage.

## Learning path

| Step | What you'll do |
|---|---|
| [1. Claude Code setup](docs/01-claude-code-setup.md) | Create a Console account, install Claude Code, log in, hook it up to VS Code |
| [2. Databricks setup & secrets](docs/02-databricks-setup.md) | Install the Databricks CLI, generate credentials, configure this repo to talk to your workspace |
| [3. The demo pipeline](docs/03-demo-pipeline.md) | Deploy and run a Bronze → Silver → Gold e-commerce pipeline as a Databricks Asset Bundle |

Start at [docs/01-claude-code-setup.md](docs/01-claude-code-setup.md).
