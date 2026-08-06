# lib

Shared Python code used across the example scripts in this project (e.g.
`hello_world/`). Not a pip-installed package — scripts add this folder to
`sys.path` at runtime:

```python
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'lib'))
```

## Contents

- [`sdk_parser/`](sdk_parser/CLAUDE.md) — human-readable formatting for
  `claude_agent_sdk` message objects.
