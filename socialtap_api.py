"""Requests to the SocialTap REST API (https://socialtap.dev/docs/)."""

from collections.abc import Generator, Mapping
from typing import Any

import requests
from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

USER_AGENT = "dify-plugin-socialtap/0.1.0"
TIMEOUT_S = 120  # a transcript of a long video can take over a minute


class SocialTapError(Exception):
    def __init__(self, message: str, code: str | None = None) -> None:
        super().__init__(message)
        self.code = code


def get(api_key: str, path: str, params: Mapping[str, Any] | None = None) -> dict[str, Any]:
    try:
        response = requests.get(
            f"https://socialtap.dev{path}",
            params={k: v for k, v in (params or {}).items() if v not in (None, "")},
            headers={"x-api-key": api_key, "user-agent": USER_AGENT},
            timeout=TIMEOUT_S,
        )
    except requests.RequestException as e:
        raise SocialTapError(f"Could not reach SocialTap: {e}") from e
    try:
        body = response.json()
    except ValueError:
        raise SocialTapError(f"SocialTap answered HTTP {response.status_code}") from None
    if response.ok:
        return body
    error = body.get("error") if isinstance(body, dict) else None
    if not isinstance(error, dict):
        raise SocialTapError(f"SocialTap answered HTTP {response.status_code}")
    raise SocialTapError(f"SocialTap {error.get('code')}: {error.get('message')}", error.get("code"))


class SocialTapTool(Tool):
    """A tool that reads one kind of data on several platforms: GET /v1/<platform>/<endpoint>."""

    endpoints: dict[str, str]  # platform -> its endpoint for this kind of data
    params: tuple[str, ...]  # the tool parameters sent as query parameters

    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        platform = tool_parameters.get("platform")
        endpoint = self.endpoints.get(platform)
        if endpoint is None:
            raise ValueError(f"Unsupported platform {platform!r}; use one of: {', '.join(self.endpoints)}")
        api_key = self.runtime.credentials["api_key"]
        result = get(api_key, f"/v1/{platform}/{endpoint}", {name: tool_parameters.get(name) for name in self.params})
        yield self.create_json_message(result)
