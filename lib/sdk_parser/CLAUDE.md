# sdk_parser

Turns the raw message objects yielded by `claude_agent_sdk.query()` into
short, human-readable lines instead of noisy dataclass reprs.

## Why

`query()` yields a union of dataclasses (`AssistantMessage`, `UserMessage`,
`SystemMessage`, `ResultMessage`, `StreamEvent`, `RateLimitEvent`), each of
which may contain `ContentBlock`s (`TextBlock`, `ThinkingBlock`,
`ToolUseBlock`, `ToolResultBlock`, ...). Printing these directly is verbose
and hard to scan. `sdk_parser` centralizes the formatting so every script in
this project can log agent runs the same, readable way.

## Layout

- `formatter.py` — the actual formatting logic (`format_message`).
- `logger.py` — `RunLogger`, per-run console + file logging.
- `__init__.py` — re-exports `format_message`, `log_message`, and
  `RunLogger` as the package's public API.

## Usage

```python
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'lib'))
from sdk_parser import log_message, RunLogger

async def main():
    with RunLogger(__file__) as logger:
        async for message in query(...):
            logger.log(log_message(message))
```

`log_message` returns `None` for messages with nothing worth showing a
human (e.g. noisy system events); `RunLogger.log()` is a no-op on falsy
input, so callers don't need their own `if line:` check.

## Logging to file

`RunLogger(caller_file)` writes every logged line to both stdout and a
per-run log file, so pass your script's `__file__`. The log file is created
under a `logs/` directory **next to the calling script** (not relative to
`sdk_parser` or the current working directory), one new file per run:

```
<script_dir>/logs/<YYYY-MM-DDTHH-MM-SS>.log
```

e.g. running `hello_world/main.py` writes to
`hello_world/logs/2026-08-06T14-23-05.log`. The `logs/` directory is
created automatically if it doesn't exist.

## Output format

- `AssistantMessage` / `UserMessage` — renders each content block:
  - `TextBlock` -> the text as-is
  - `ThinkingBlock` -> `(thinking) ...` (omitted if empty)
  - `ToolUseBlock` -> `-> using tool {name}({input})`
  - `ToolResultBlock` -> `[ok]`/`[error] tool result: {content}`
  - Returns `None` if the message ends up with no content lines.
- `SystemMessage` -> `[system:{subtype}]`, or `None` for noisy subtypes
  (currently `thinking_tokens`).
- `ResultMessage` -> `[done] {turns} turn(s), {ms}ms, ${cost} - {result}`
- `StreamEvent` / `RateLimitEvent` -> `None`; low-signal for a human log.
- Anything else falls back to `str(message)`.

## Adding a new message/block type

Add an `isinstance` branch in `formatter.py`'s `_format_content_block` (for
new `ContentBlock` types) or `format_message` (for new `Message` types).
