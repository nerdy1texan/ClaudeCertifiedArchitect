"""Formatting logic for claude_agent_sdk message objects.

`query()` from claude_agent_sdk yields dataclass instances (AssistantMessage,
UserMessage, SystemMessage, ResultMessage, StreamEvent, RateLimitEvent), each
possibly containing ContentBlocks (TextBlock, ThinkingBlock, ToolUseBlock,
ToolResultBlock, ...). Their default repr is noisy, so this module turns them
into short human-readable lines.
"""

from claude_agent_sdk import (
    AssistantMessage,
    RateLimitEvent,
    ResultMessage,
    StreamEvent,
    SystemMessage,
    UserMessage,
)
from claude_agent_sdk.types import (
    TextBlock,
    ThinkingBlock,
    ToolResultBlock,
    ToolUseBlock,
)


def _format_content_block(block) -> str:
    if isinstance(block, TextBlock):
        return block.text
    if isinstance(block, ThinkingBlock):
        return f"(thinking) {block.thinking}" if block.thinking.strip() else ""
    if isinstance(block, ToolUseBlock):
        return f"-> using tool {block.name}({block.input})"
    if isinstance(block, ToolResultBlock):
        mark = "[error]" if block.is_error else "[ok]"
        return f"{mark} tool result: {block.content}"
    return str(block)


def _format_content(content) -> str:
    if isinstance(content, str):
        return content
    lines = [line for line in (_format_content_block(block) for block in content) if line]
    return "\n".join(lines)


# SystemMessage subtypes that carry no useful info for a human-readable log.
_NOISY_SYSTEM_SUBTYPES = {"thinking_tokens"}


def format_message(message) -> str | None:
    """Return a short, human-readable string for a claude_agent_sdk message,
    or None if the message has nothing worth showing a human (caller should
    skip printing in that case)."""
    if isinstance(message, AssistantMessage):
        return _format_content(message.content) or None

    if isinstance(message, UserMessage):
        return _format_content(message.content) or None

    if isinstance(message, ResultMessage):
        return (
            f"[done] {message.num_turns} turn(s), "
            f"{message.duration_ms}ms, "
            f"${message.total_cost_usd or 0:.4f} - {message.result}"
        )

    if isinstance(message, SystemMessage):
        if message.subtype in _NOISY_SYSTEM_SUBTYPES:
            return None
        return f"[system:{message.subtype}]"

    if isinstance(message, (StreamEvent, RateLimitEvent)):
        # Low-signal for a human-readable log; nothing to show.
        return None

    return str(message)


def log_message(message) -> str | None:
    """Public entry point used by example scripts to print a message.

    Returns None when there's nothing worth printing for this message —
    callers should skip printing in that case, e.g.:

        line = log_message(message)
        if line:
            print(line)
    """
    return format_message(message)
