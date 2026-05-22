# Learning Notes — MCP & Developer Tooling

## How an MCP Server Works

An MCP server is three things:

1. **`server.py`** — A Python file with functions decorated as tools
   - `FastMCP(name="...")` creates the server
   - `@mcp.tool()` turns a function into a tool the AI can call
   - `mcp.run(transport="stdio")` starts the server
2. **`venv/`** — A virtual environment with the MCP library installed
3. **`.cursor/mcp.json`** — A config file that tells Cursor how to find and start the server

### How they work together

```
Cursor starts up
  → Reads .cursor/mcp.json → "I see a server called calendar-mcp"
  → Runs the command: venv/bin/python3 server.py
  → server.py starts → registers the get_today tool
  → AI agent can now see and call get_today
  → You ask "What's today?" → AI calls get_today → returns the date
```

### Setup steps (what I did)

1. Installed Python via Homebrew (`brew install python@3.12`)
2. Created a virtual environment (`python3 -m venv venv`)
3. Activated it (`source venv/bin/activate`)
4. Installed the MCP framework (`pip install mcp`)
5. Wrote `server.py` with one tool (`get_today`)
6. Created `run_server.sh` as a shortcut to start the server
7. Created `.cursor/mcp.json` to tell Cursor about the server

---

## Key Concepts

### Cursor Extensions vs. MCP vs. Skills

| | Extension (Plugin) | MCP | Skill |
|---|---|---|---|
| Extends | The editor UI | The AI's capabilities | The AI's knowledge |
| Gives Cursor | New editor features | New tools for external systems | Instructions on how to approach tasks |
| Runs as | Code inside the IDE | A separate server | A text file the AI reads |
| Example | Python syntax highlighting | Query Google Calendar | "Format prep docs this way" |

### MCP vs. APIs

- **API** — A contract between software: "send this format, get that format back." Designed for developers writing code.
- **MCP** — A standardized wrapper that makes APIs usable by AI agents. The MCP server handles the messy API details internally; the AI just calls a clean tool.
- MCP doesn't replace APIs — it wraps them so the AI can use them.

### How an MCP tool can grow

- A tool can do anything a Python function can: return a date, read a file, do math (no API needed)
- To connect to external services (Google Calendar, Slack, databases), you'd add API-handling code *inside* the tool function
- The AI never sees the API complexity — it just calls the tool

---

## Software Production at a Company Like Intuit

### The pipeline: code to production
1. **Write code** — Developer works locally in their IDE (inner loop — fast, personal)
2. **Commit & push** — Save changes, upload to GitHub, open a Pull Request
3. **Code review** — Other engineers review the PR on GitHub
4. **Build** — CI server compiles code into a deployable artifact (e.g., Docker container)
5. **Test** — Automated unit tests, integration tests, security scans
6. **Deploy to staging** — Push to a test replica of production
7. **Deploy to production** — Push to live servers (real users)
8. **Monitor** — Watch dashboards for errors, performance issues

### Inner loop vs. outer loop
- **Inner loop** — Local: write, run, debug, commit (seconds–minutes, just you)
- **Outer loop** — Shared: code review, CI/CD, deploy (minutes–hours, involves the team + automation)

### Fabrics at Intuit
- **UX Fabric** (front-end) — Shared UI components, design system, accessibility standards
- **Services Fabric** (back-end) — Standardized microservice templates, APIs, auth, logging, deployment
- **Data Fabric** (data layer) — Data pipelines, catalogs, access controls, compliance

"Fabric" = a platform layer that weaves many tools and standards into a unified experience for developers.

---

## Useful Terminal Commands

| Command | What it does |
|---|---|
| `pwd` | Print working directory |
| `cd "path"` | Change directory |
| `ls` | List files |
| `mkdir "name"` | Create a folder |
| `touch filename` | Create an empty file |
| `sudo` | Run as admin |
| `chown -R user folder` | Change folder ownership |
| `brew install pkg` | Install via Homebrew |
| `python3 -m venv venv` | Create virtual environment |
| `source venv/bin/activate` | Activate virtual environment |
| `pip install pkg` | Install Python package |
