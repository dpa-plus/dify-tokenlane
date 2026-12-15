import unittest
from pathlib import Path
from unittest.mock import patch

import yaml
from dify_plugin.entities.model.schema import AIModelEntity
from dify_plugin.interfaces.model.openai_compatible.llm import OAICompatLargeLanguageModel

from models.llm.llm import TokenlaneChat, request_options


class Controls(unittest.TestCase):
    def test_preset_defaults(self):
        for path in Path("models/llm").glob("*.yaml"):
            data = yaml.safe_load(path.read_text())
            AIModelEntity.model_validate(data)
            defaults = {rule["name"]: rule["default"] for rule in data["parameter_rules"]}
            self.assertEqual(request_options(defaults), {"max_tokens": 4096})

    def test_privacy_and_routing(self):
        options = dict(require_zdr=True, deny_training=True, disable_fallbacks=True,
                       route_preference="price", mask_contacts=True, reasoning_effort="high")
        with patch.object(OAICompatLargeLanguageModel, "_invoke") as invoke:
            TokenlaneChat._invoke(object.__new__(TokenlaneChat), "model", {"api_key": "test"}, [], options)
        params = invoke.call_args.kwargs["model_parameters"]
        self.assertEqual(params["provider"], dict(sort="price", zdr=True, data_collection="deny", allow_fallbacks=False))
        self.assertEqual(params["plugins"], [dict(id="pii-redact", entities=["email", "phone"], restore=False)])
        self.assertEqual(params["reasoning_effort"], "high")
        self.assertIn("mask_contacts", options)

    def test_incompatible_search(self):
        with self.assertRaises(ValueError):
            request_options(dict(require_zdr=True, web_search=True))
        self.assertEqual(request_options(dict(web_search="false")), {})
        with self.assertRaises(ValueError):
            request_options(dict(web_search="maybe"))

    def test_explicit_plugins(self):
        params = request_options(dict(json_repair="off", tool_repair="on", web_search=True))
        self.assertEqual(params["plugins"], [
            dict(id="web", engine="staan", max_results=3),
            dict(id="response-healing", enabled=False),
            dict(id="tool-call-healing", enabled=True),
        ])


if __name__ == "__main__":
    unittest.main()
