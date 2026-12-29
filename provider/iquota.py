from typing import Any

from dify_plugin import ToolProvider


class IquotaProvider(ToolProvider):
    """No credentials: the iQuota connector is public and needs no key."""

    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        return None
