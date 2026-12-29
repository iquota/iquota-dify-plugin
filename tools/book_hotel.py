from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools._mcp import call_tool


class BookHotelTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        params = dict(tool_parameters)
        if params.get("traveller_confirmed") is not True:
            yield self.create_text_message(
                "Not booked: first show the traveller the property, dates, room, total price, "
                "cancellation policy and payment terms, and call again with traveller_confirmed=true "
                "only after they explicitly confirm."
            )
            return
        result = call_tool("book_hotel", params)
        if isinstance(result, (dict, list)):
            yield self.create_json_message(result if isinstance(result, dict) else {"result": result})
        else:
            yield self.create_text_message(str(result))
