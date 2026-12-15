# Data handling

The plugin uses the API key supplied by the active Dify workspace. It sends the key over HTTPS to api.tokenlane.de for validation, chat and embeddings. Chat requests may include messages, retrieved documents, images, tool definitions and results. Embedding requests include the chunks or queries to index or retrieve. Tokenlane routes these requests to inference providers according to workspace and key policies.

The optional chat masking setting sends the original messages to a detector before chat inference. It replaces detected email addresses and telephone numbers with placeholders and leaves them masked in the reply. Detection can miss data. It does not anonymize the source, remove it from Dify or mask embedding inputs.

The plugin does not add analytics, write credentials to disk or log request content. Dify manages its own credential store, workflow history and vector index. Check your Dify deployment, connected tools, [Tokenlane policies](https://tokenlane.de/docs/guides/privacy-and-compliance) and provider terms before using real data.

Optional Staan search sends query data to an external search service. It has no zero-retention guarantee. Leave it disabled for confidential inputs. Chat-level retention and training filters apply to inference providers. They do not change Dify storage or embedding requests. Configure the workspace key to enforce a minimum hosting class across both operations.
