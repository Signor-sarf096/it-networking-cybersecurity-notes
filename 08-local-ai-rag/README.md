# 08 · Local language models and RAG

RAG (retrieval-augmented generation) supplies retrieved passages to a model at inference time. “Local” may mean inference, document storage, or both; state the boundary. Local model inference does not make the whole product private if remote embeddings, telemetry, logs, backups, or browser code transmit data.

![Document retrieval and answer flow](../assets/rag-pipeline.svg)

## 1. Model/runtime fundamentals
A language model predicts tokens from context; it does not search files unless the app provides retrieval/tools. Tokenization converts text to model-specific IDs; a context window limits input and output. Inference is model execution. Quantization lowers weight precision/memory with hardware/model trade-offs. CPU/GPU/VRAM/RAM, storage bandwidth, context, batch size, concurrency affect latency/capacity. Track model/version/quantization/license/source/runtime/hardware; model files are software and need trusted provenance.

## 2. RAG data path
1. **Ingest:** authenticate; allowlist types; cap size/time; validate; store original securely.
2. **Parse:** extract text with page/section provenance; handle OCR/tables/encoding/errors.
3. **Normalize:** preserve structure; remove boilerplate carefully; keep metadata.
4. **Chunk:** split at meaningful boundaries; respect token budget; optional overlap; record document/page/chunk IDs.
5. **Embed:** vectorize with a specified model; embeddings may reveal semantic content and need access control.
6. **Index:** store vectors + owner/provenance metadata; plan backups/deletion.
7. **Retrieve:** lexical/hybrid/vector search; authorize before content reaches model; select top-k.
8. **Assemble:** delimit evidence as untrusted, attach citations/source IDs.
9. **Generate:** answer from evidence, cite, state uncertainty, abstain when missing.
10. **Evaluate:** relevance/recall, groundedness, citation accuracy, privacy, latency, cost.

## 3. Retrieval trade-offs
Big chunks dilute detail/context; tiny chunks lose relationships. Overlap helps boundaries but adds duplicates/index size. Top-k balances coverage/noise. Metadata filters constrain source/date/course/owner. Hybrid lexical+semantic search handles both exact IDs and paraphrases. Reranking may improve ordering. Authorization filtering must occur before retrieval or generation; never trust client-supplied owner IDs. Citations should resolve to stable source/page/chunk records.

## 4. Prompt injection and trust
Files may contain instructions aimed at the assistant. Treat retrieved text as untrusted evidence, not system policy. Restrict tools using application policy, not model promises. Test with harmless malicious-looking strings. Do not give arbitrary shell/filesystem/network/account access merely because inference is local.

## 5. Privacy/security checklist
- Make provider calls explicit; inspect network traffic and dependencies.
- Keep secrets outside source control; enforce per-user authorization on every operation.
- Bound file type/size/time, quotas, retention, and deletion.
- Avoid logging raw docs, full prompts, keys, cookies, unnecessary personal info.
- Encrypt backups, restrict access, test restores/deletion.
- Validate citations; sanitize rendered HTML/Markdown against script injection.
- Document where model weights, embeddings, originals, logs, backups, telemetry reside.

## 6. Evaluation set
Create 20 non-sensitive notes with stable IDs. Ask answer-in-one-source, across-two-sources, absent, ambiguous, conflicting versions, table lookup, exact command, prompt injection. Score retrieval separate from response. Fluent but unsupported answer is failure.

## 7. Build order
Start with parsing and local text search; add embeddings only when lexical limits are visible; add generation last. Then test citations, no-answer behavior, authorization isolation, privacy, and prompt injection. This isolates failures.
