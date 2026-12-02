# Articles

Implementation-first AI engineering articles in **Markdown**, accompanied by complete runnable projects.

## Articles

- [When Does an AI Tool Need MCP?](articles/when-to-use-mcp/article.md) — [Runnable Python example](examples/when-to-use-mcp/README.md)

- [How Much Accuracy Can a Video Classifier Get From the Room Alone?](articles/video-split-leakage/article.md) — [Runnable experiment](examples/video-split-leakage/README.md) · [Medium import page](https://faheemkhaskheli9.github.io/Articles/articles/video-split-leakage/)

- [Are We Wasting Billions of Parameters Storing Knowledge?](articles/external-knowledge-reasoning/article.md) — Literature review and proposed experiment on factual storage versus reasoning capacity.

- [We Can Map a Brain. Why Can't We Build One?](articles/brain-model-gaps/article.md) — [Runnable example](examples/brain-model-gaps/README.md) · [Medium import page](https://faheemkhaskheli9.github.io/Articles/articles/brain-model-gaps/)

- [Most of Your LLM Calls Don't Need an LLM](articles/llm-cascade/article.md) — [LLM cascade Python example](examples/llm-cascade/README.md) · [Medium import page](https://faheemkhaskheli9.github.io/Articles/articles/llm-cascade/)
- [My AI Controller Earned More Reward. Did It Actually Get Better?](articles/reward-is-not-success/article.md) — [Runnable proxy-vs-goal example](examples/reward-is-not-success/README.md) · [Medium import page](https://faheemkhaskheli9.github.io/Articles/articles/reward-is-not-success/)
- [Stop Asking Your LLM to Write Safe SQL. Make the Database Refuse Unsafe SQL.](articles/text-to-sql-guard/article.md) — [Text-to-SQL guard Python example](examples/text-to-sql-guard/README.md) · [Medium import page](https://faheemkhaskheli9.github.io/Articles/articles/text-to-sql-guard/)
- [Your AI Agent Understood the Request. Did It Send the Right Amount?](articles/multilingual-tool-guard/article.md) — [Multilingual tool-call guard Python example](examples/multilingual-tool-guard/README.md) · [Medium import page](https://faheemkhaskheli9.github.io/Articles/articles/multilingual-tool-guard/)
- [Your AI Cited a Source. Did the Source Actually Say That?](articles/verifiable-legal-rag/article.md) — [Verifiable legal RAG Python example](examples/verifiable-legal-rag/README.md) · [Medium import page](https://faheemkhaskheli9.github.io/Articles/articles/verifiable-legal-rag/)
- [Your AI Agent Didn't Learn. It Just Remembered.](articles/your-ai-agent-didnt-learn-it-just-remembered/article.md) — [Verified mistake-memory Python example](examples/verified-mistake-memory/README.md)
- [Your Fastest AI Model Might Be Your Most Expensive Deployment](articles/edge-inference-economics/article.md) — [Edge inference economics Python example](examples/edge-inference-economics/README.md)
- [Stop Making Your LLM Solve the Same Problem Twice](articles/reasoning-cache/article.md) — [Reasoning-cache Python example](examples/reasoning-cache/README.md)
- [The Tool Call Was Correct. The AI Agent Was Still Wrong](articles/the-tool-call-was-correct-the-ai-agent-was-still-wrong/source.md) — [Agent evaluation example](examples/agent-reliability/README.md)

## Article format: Markdown is the source of truth

**All future articles and substantial revisions must be committed as Markdown (.md), not HTML.** Use `articles/<slug>/article.md` for new articles. Older HTML files remain available only to avoid breaking existing URLs; they are not the editable article source.

- Use GitHub-flavored Markdown headings, links, numbered steps, and fenced, language-labeled code blocks.
- Prioritize practical implementation: when to use the technique, a realistic scenario, working code, validation, testing, expert tradeoffs, and documented limitations.
- Include companion projects in `examples/<slug>/` with setup instructions, requirements, `.env.example` when applicable, tests, and VS Code launch configuration.
- Verify claims and link research sources. Distinguish reported research results from measurements taken in the example.
- Run relevant tests and commit articles and their companion code to Git. Never commit credentials.

## Publishing to Medium: import the HTML edition

Do not paste Markdown into Medium. It leaves empty numbered items, blank code blocks and code squeezed onto one line. Instead:

1. Build the HTML edition: `python tools/build_medium_html.py <slug>` (writes `articles/<slug>/index.html`).
2. Commit and push; GitHub Pages serves it at `https://faheemkhaskheli9.github.io/Articles/articles/<slug>/`.
3. In Medium, open **Import a story** (https://medium.com/p/import), paste that URL and import.
4. Review the imported draft once before publishing, especially code blocks.

The builder keeps list items in one tight list, writes code as `<pre>` with `<br>` line breaks, drops blank lines inside code and refuses empty blocks or split numbered lists. `python tools/build_medium_html.py <slug> --check` fails when the HTML is out of date.

## Medium mobile limitation

GitHub renders Markdown automatically, but **Medium's Android app does not reliably convert pasted Markdown into styled Medium headings and code blocks**. Markdown is now the preferred repository source format, not a guarantee of automatic mobile formatting in Medium. Use Medium's own formatting controls or a desktop Markdown-to-rich-text workflow and check the published draft.

## Medium mobile: avoid empty numbered items and blank code blocks

Medium Android can create empty numbered-list items and code blocks when converted content is edited. Keep the full technical [Markdown article](articles/reasoning-cache/article.md) as canonical; use the [mobile paste edition](articles/reasoning-cache/medium-mobile.md) for Medium Android. The mobile edition remains a `.md` file but contains only ordinary paragraphs and plain section titles, without fenced code, automatic list syntax, or tables, and links to runnable code on GitHub.

To repair an existing Medium draft, delete empty numbered entries and unused code blocks in Medium or paste the mobile edition into a fresh draft. Changing GitHub does not automatically update an existing Medium draft. Apply Medium's native heading styles where desired. This reduces risk but does not guarantee behavior of the Medium editor.

## Legacy HTML

Existing `articles/reasoning-cache/index.html` and `articles/reasoning-cache/medium/index.html` are retained for old links only. Do not generate additional HTML article editions unless explicitly requested.

## Reference

[CPU-ARC](https://arxiv.org/abs/2611.09891) inspired the reasoning-cache article. The accompanying code is an independent and narrowly scoped educational implementation.
