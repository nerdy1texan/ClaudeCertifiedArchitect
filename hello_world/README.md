# hello_world

Minimal example of using `claude_agent_sdk` to run an agent that finds and
fixes a bug in `hello_world.rb`.

## Files

- `main.py` — runs `query()` with `Read`/`Edit`/`Bash` tools allowed, and
  prints each message via [`sdk_parser.log_message`](../lib/sdk_parser/CLAUDE.md)
  for readable output.
- `hello_world.rb` — the buggy Ruby file the agent is asked to fix.
- `requirements.txt` — Python dependencies for this script.

## Run

```powershell
~\venv\cca-prep-venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```
# ClaudeCertifiedArchitect
