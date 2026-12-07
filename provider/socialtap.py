from typing import Any

from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

import socialtap_api


class SocialTapProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        try:
            socialtap_api.get(credentials.get("api_key", ""), "/v1/account")
        except socialtap_api.SocialTapError as e:
            # forbidden: the key is valid but its scopes leave out reading the account.
            if e.code != "forbidden":
                raise ToolProviderCredentialValidationError(str(e)) from e
