from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools._mcp import call_tool


class CheckRateTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        params = dict(tool_parameters)
        pass
        result = call_tool("check_rate", params)
        if isinstance(result, (dict, list)):
            yield self.create_json_message(result if isinstance(result, dict) else {"result": result})
        else:
            yield self.create_text_message(str(result))
