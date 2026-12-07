import unittest
from pathlib import Path
from unittest import mock

import yaml
from dify_plugin import Tool
from dify_plugin.core.utils.class_loader import load_single_subclass_from_source
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

import socialtap_api
from provider.socialtap import SocialTapProvider

ROOT = Path(__file__).resolve().parent.parent


def response(status: int, body: dict) -> mock.Mock:
    return mock.Mock(status_code=status, ok=status < 400, json=mock.Mock(return_value=body))


class ToolDeclarations(unittest.TestCase):
    def test_each_tool_class_matches_its_yaml(self) -> None:
        provider = yaml.safe_load((ROOT / "provider/socialtap.yaml").read_text())
        for path in provider["tools"]:
            with self.subTest(path):
                declaration = yaml.safe_load((ROOT / path).read_text())
                source = declaration["extra"]["python"]["source"]
                tool = load_single_subclass_from_source(
                    module_name=source.removesuffix(".py").replace("/", "."),
                    script_path=str(ROOT / source),
                    parent_type=Tool,
                )
                params = declaration["parameters"]
                self.assertEqual(params[0]["name"], "platform")
                self.assertEqual([o["value"] for o in params[0]["options"]], list(tool.endpoints))
                self.assertEqual([p["name"] for p in params[1:]], list(tool.params))


class Client(unittest.TestCase):
    @mock.patch("socialtap_api.requests.get", return_value=response(200, {"data": {}}))
    def test_sends_the_key_and_drops_empty_params(self, get: mock.Mock) -> None:
        socialtap_api.get("st_live_x", "/v1/tiktok/posts", {"handle": "nasa", "cursor": ""})
        self.assertEqual(get.call_args.kwargs["params"], {"handle": "nasa"})
        self.assertEqual(get.call_args.kwargs["headers"]["x-api-key"], "st_live_x")

    @mock.patch("socialtap_api.requests.get", return_value=response(404, {"error": {"code": "not_found", "message": "No such post."}}))
    def test_raises_the_api_error(self, _: mock.Mock) -> None:
        with self.assertRaises(socialtap_api.SocialTapError) as caught:
            socialtap_api.get("st_live_x", "/v1/tiktok/post", {"url": "1"})
        self.assertEqual(caught.exception.code, "not_found")
        self.assertIn("No such post.", str(caught.exception))


class Credentials(unittest.TestCase):
    def test_a_key_without_account_scope_is_valid(self) -> None:
        with mock.patch("socialtap_api.requests.get", return_value=response(403, {"error": {"code": "forbidden"}})):
            SocialTapProvider()._validate_credentials({"api_key": "st_live_x"})

    def test_an_unknown_key_is_refused(self) -> None:
        with mock.patch("socialtap_api.requests.get", return_value=response(401, {"error": {"code": "unauthorized"}})):
            with self.assertRaises(ToolProviderCredentialValidationError):
                SocialTapProvider()._validate_credentials({"api_key": "st_live_x"})


if __name__ == "__main__":
    unittest.main()
