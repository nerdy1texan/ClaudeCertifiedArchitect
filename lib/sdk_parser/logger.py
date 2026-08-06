"""Per-run file logging, alongside console output, for scripts using
claude_agent_sdk.

Each RunLogger instance creates one timestamped log file per run, in a
`logs/` directory relative to the calling script (not relative to this
library or the current working directory).
"""

import os
from datetime import datetime


class RunLogger:
    """Writes each logged line to both stdout and a per-run log file.

    Usage:
        logger = RunLogger(__file__)  # -> <script_dir>/logs/<timestamp>.log

        async for message in query(...):
            logger.log(log_message(message))
    """

    def __init__(self, caller_file: str, log_dir_name: str = "logs"):
        script_dir = os.path.dirname(os.path.abspath(caller_file))
        self.log_dir = os.path.join(script_dir, log_dir_name)
        os.makedirs(self.log_dir, exist_ok=True)

        # ISO-style, human-readable, filesystem-safe timestamp, e.g.
        # 2026-08-06T14-23-05
        timestamp = datetime.now().strftime("%Y-%m-%dT%H-%M-%S")
        self.log_path = os.path.join(self.log_dir, f"{timestamp}.log")
        self._file = open(self.log_path, "a", encoding="utf-8")

    def log(self, line) -> None:
        """Print `line` to stdout and append it to this run's log file.
        No-op if `line` is falsy (e.g. None from log_message)."""
        if not line:
            return
        print(line)
        self._file.write(line + "\n")
        self._file.flush()

    def close(self) -> None:
        self._file.close()

    def __enter__(self) -> "RunLogger":
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        self.close()
