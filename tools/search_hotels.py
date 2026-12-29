from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools._mcp import call_tool


class SearchHotelsTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        params = dict(tool_parameters)
        ages = params.get("children_ages")
        if isinstance(ages, str):
            params["children_ages"] = [int(a) for a in ages.replace(";", ",").split(",") if a.strip()]
        for k in ("adults", "rooms"):
            if params.get(k) is not None:
                params[k] = int(params[k])
        result = call_tool("search_hotels", params)
        if isinstance(result, (dict, list)):
            yield self.create_json_message(result if isinstance(result, dict) else {"result": result})
        else:
            yield self.create_text_message(str(result))
