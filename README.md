<p align="center">
  <a href="https://tokenlane.de/"><img src="https://raw.githubusercontent.com/dpa-plus/dify-tokenlane/main/.github/assets/tokenlane.png" width="100%" alt="Tokenlane for Dify" /></a>
</p>

<p align="center">
  <a href="https://marketplace.dify.ai/plugin/tokenlane/tokenlane"><strong>Install from Dify Marketplace</strong></a> &nbsp;·&nbsp; <a href="#try-knowledge-retrieval"><strong>Knowledge retrieval</strong></a> &nbsp;·&nbsp; <a href="PRIVACY.md"><strong>Privacy</strong></a> &nbsp;·&nbsp; <a href="https://tokenlane.de/docs/guides/dify"><strong>Setup guide</strong></a>
</p>

Build a Dify chat app that answers questions from your own documents. Use **BGE-M3** to find relevant passages and choose one of three chat models to write the answer.

## Install

You need a Tokenlane business account and permission to manage model providers in your Dify workspace. Tokenlane charges for model calls.

1. As a workspace owner or admin, install [Tokenlane from the Dify Marketplace](https://marketplace.dify.ai/plugin/tokenlane/tokenlane).
2. Create a dedicated [Tokenlane inference key](https://tokenlane.de/keys) with a spending limit for this workspace.
3. In Dify Cloud, open [Integrations → Model Provider](https://docs.dify.ai/en/cloud/use-dify/workspace/model-providers). On the **Tokenlane** card, select **Add API Key** and paste the key into **Workspace API key**.

The plugin runtime needs outbound HTTPS access to `api.tokenlane.de` on port 443. Validation calls `GET /v1/key` without generating tokens. Each workspace sees the same four presets. Tokenlane checks model access when you send a request.

<details>
<summary>Build from source for local development</summary>

Use the [Dify plugin CLI](https://github.com/langgenius/dify-plugin-daemon/releases) to package the checkout.

```sh
git clone https://github.com/dpa-plus/dify-tokenlane.git
dify plugin package ./dify-tokenlane -o tokenlane.difypkg
```

Install the local package if your workspace allows it, then follow steps 2 and 3 above.

</details>

## Choose a model

| Task | Model |
| --- | --- |
| Chat and tool calling | DeepSeek V4.1 Flash 1017, GLM 5.3 Flash or Kimi K3.1 Pro |
| Document indexing and queries | BGE-M3 |

## Try knowledge retrieval

1. Add a document containing **Project Birch ships on 18 March.** to a test knowledge base.
2. Index it with BGE-M3. Use the same model for queries and rebuild the index if you change models.
3. Pass the question to both **Knowledge Retrieval** and the **LLM** node. In **Context**, select the retrieval node’s `result` variable. Insert **Context** in the system instructions and ask the model to answer only from the retrieved passages.
4. Ask **When does Project Birch ship?** Check that the retrieved passage and the answer both mention **18 March**.

## Routing

Start with automatic routing and the default reasoning setting. Choose **Latency** for a shorter wait before the first token, **Throughput** for faster generation or **Price** to prefer cheaper eligible routes. Workspace policies always apply.

## Privacy and failover

For an internal knowledge base, set **Privacy and storage → Jurisdiction** on a dedicated Tokenlane key before indexing. Choose **EU-operated** or **Sovereign EU** to enforce a hosting class across chat and embeddings. The [key policy](https://tokenlane.de/docs/guides/privacy-and-compliance) applies to every eligible route, including fallbacks.

In a Dify chat node, require zero provider retention or exclude training on customer data. These filters can narrow the key policy. If no eligible route remains, the call fails. Disable fallback to avoid switching routes. To apply restrictions to embeddings too, set them on the key.

## Controls and costs

**Web search** sends a search query to Staan on each enabled call, requests up to three results and incurs additional charges. It requires the web_search permission and cannot be combined with zero data retention. Keep search off for private knowledge bases.

The chat node can mask phone numbers and emails before inference. This is off by default, uses an extra detector and can incur charges. It does not cover indexing or Dify storage. See [privacy](PRIVACY.md). For structured workflows, use Dify's tools. Choose auto, on or off for [tool call repair](https://tokenlane.de/docs/guides/tool-call-healing) and [JSON repair](https://tokenlane.de/docs/guides/json-healing). Auto leaves the gateway default in place.

The listed EUR rates are catalog estimates from 15 December 2026. Routing, cache use, processing and fees affect the final amount. Check the Tokenlane workspace receipt. A valid key does not guarantee model access or available credit.

To disconnect, switch affected workflows and knowledge bases first. Remove the credential in Dify and revoke it in Tokenlane.

---

[Tokenlane](https://tokenlane.de/) · [Integration examples](https://github.com/dpa-plus/tokenlane-examples) · [Report an issue](https://github.com/dpa-plus/dify-tokenlane/issues)

Keep keys, prompts and customer data out of public issues.
