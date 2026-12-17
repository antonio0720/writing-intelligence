# Writing Intelligence 11.0.0 — Studio

Antonio T. Smith Jr. · Density6 LLC

Provide a browser and CLI that work without Claude. Keep independent code, local processing, reviewable proposals and explicit refusal. Do not import third-party training data, model weights, source, UI or proprietary scoring logic.

1. Share the v10 revision engine. Add paragraph ordering, sample comparison, Python comment editing with syntax checks, and numeric parsing.
2. Measure style against two writer-supplied labeled corpora. Compare line edits and checked whole rewrites locally and report the actual model, input and score. Never infer authorship or promise the behavior of another system.
3. Search authorized local documents by matching word sequences. Expose coverage. No proprietary database credentials or hosted search dependency.
4. Offer local generation with exact count validation and consent for style samples. A missing model, changed anchor or unmet target stops delivery. Use original local heuristics for model-free editing.
5. Test the CLI, loopback-only server, browser interactions, negative paths, package extraction and prior suites. Release a separate Studio archive and companion skills from the tested commit. Stop on drift or failure. Keep v10 as rollback.
