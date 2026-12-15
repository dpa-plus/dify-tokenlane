from dify_plugin.interfaces.model.openai_compatible.llm import OAICompatLargeLanguageModel


def request_options(parameters):
    params = dict(parameters)
    provider = dict(params.pop("provider", {}) or {})
    plugins = list(params.pop("plugins", []) or [])

    def enabled(name):
        value = params.pop(name, False)
        if value is True or value == "true":
            return True
        if value is False or value == "false" or value is None:
            return False
        raise ValueError(f"Expected a boolean for {name}")

    sort = params.pop("route_preference", "auto")
    if sort != "auto":
        provider["sort"] = sort
    if enabled("require_zdr"):
        provider["zdr"] = True
    if enabled("deny_training"):
        provider["data_collection"] = "deny"
    if enabled("disable_fallbacks"):
        provider["allow_fallbacks"] = False
    if enabled("mask_contacts"):
        plugins.append({"id": "pii-redact", "entities": ["email", "phone"], "restore": False})
    if enabled("web_search"):
        if provider.get("zdr"):
            raise ValueError("Turn off Staan search to require zero data retention.")
        plugins.append({"id": "web", "engine": "staan", "max_results": 3})
    for name, plugin in (("json_repair", "response-healing"), ("tool_repair", "tool-call-healing")):
        choice = params.pop(name, "auto")
        if choice not in ("auto", "on", "off"):
            raise ValueError(f"Unknown repair setting for {name}")
        if choice != "auto":
            plugins.append({"id": plugin, "enabled": choice == "on"})
    if provider:
        params["provider"] = provider
    if plugins:
        params["plugins"] = plugins
    if params.get("reasoning_effort") == "auto":
        params.pop("reasoning_effort")
    return params


class TokenlaneChat(OAICompatLargeLanguageModel):
    def _invoke(self, model, credentials, prompt_messages, model_parameters,
                tools=None, stop=None, stream=True, user=None):
        return super()._invoke(
            model=model,
            credentials={"api_key": credentials["api_key"], "endpoint_url": "https://api.tokenlane.de/v1",
                         "mode": "chat", "function_calling_type": "tool_call"},
            prompt_messages=prompt_messages, model_parameters=request_options(model_parameters),
            tools=tools, stop=stop, stream=stream,
        )
