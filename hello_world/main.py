import asyncio
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'lib'))
from sdk_parser import log_message, RunLogger

from claude_agent_sdk import query, ClaudeAgentOptions

print('running fix agent')
async def main():
  with RunLogger(__file__) as logger:
    async for message in query(
      prompt="Find and fix the bug in hello_world.rb",
      options=ClaudeAgentOptions(allowed_tools=["Read", "Edit", "Bash"]),
    ):
      logger.log(log_message(message))

asyncio.run(main())