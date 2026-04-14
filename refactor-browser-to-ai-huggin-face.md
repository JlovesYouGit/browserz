<!-- refactor-browser-to-ai-huggin-face.md -->
# Refactor Plan: Chromium Codespace ➜ Hugging-Face AI Browser (Comet-style)

> Status  DRAFT v0.3  |  Owner  @your-handle  |  Target GA  2025-Q2

---

## 1. Vision & Motivation
We want to turn our **Chromium-based codespace** into an **agentic AI browser** comparable to Perplexity's Comet:

*   Conversational navigation (`"Book me a table tonight"`)
*   On-page context awareness (summaries, Q&A, annotations)
*   Agentic task execution (forms, multi-tab workflows)
*   Privacy-first hybrid AI (local small models + cloud LLM fallback)
*   One-click migration for existing Chrome/Edge users

### Why Hugging Face?
*   Open-weight models → zero vendor lock-in
*   `transformers.js` + `onnxruntime-web` → in-browser inference
*   Hub integrations (datasets, spaces, inference endpoints)
*   Built-in RLHF & evaluation tools

---

## 2. Functional Requirements (FR)

| ID  | Requirement (user voice) | Priority | Verification |
|-----|--------------------------|----------|--------------|
| FR-1 | "Summarise this 30-page PDF in 3 bullets" | P0 | Lighthouse test ≤1.5 s TTI |
| FR-2 | "Find the cheapest GPU on Amazon & add to cart" | P0 | e2e puppeteer script |
| FR-3 | "@tabs collect headings from all open tabs" | P1 | unit test `TabManager` |
| FR-4 | Voice input / output | P2 | WebSpeech API coverage |
| FR-5 | One-click Chrome extension import | P0 | ≥95 % success rate |

---

## 3. Non-Functional Requirements (NFR)

| Metric | Target | Tooling |
|--------|--------|---------|
| First token latency | ≤300 ms | Chrome DevTools |
| Bundle size delta | +≤2 MB gzipped | webpack-bundle-analyzer |
| LCP on M3 Mac | ≤1.8 s | Lighthouse CI |
| Privacy | No 3rd-party telemetry without opt-in | OSS review |
| Accessibility | WCAG 2.2 AA | axe-core |

---

## 4. High-Level Architecture

```
┌────────────────────────────────────────────────────────────┐
│  Chromium Shell (existing)                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐   │
│  │AI Side-panel │  │Content Script│  │Background SW │   │
│  │(React+Vite)  │◄─┤(injected)    │◄─┤(Node+TS)     │   │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘   │
│         │ WebRTC│         │postMessage│      │fetch      │
│         ▼         ▼               ▼               ▼       │
│  ┌────────────────────────────────────────────────────┐   │
│  │  Hugging Face Inference Layer                     │   │
│  │  • transformers.js (local)                        │   │
│  │  • HF Inference Endpoint (cloud fallback)         │   │
│  │  • Personal Knowledge Graph (IndexedDB)           │   │
│  └────────────────────────────────────────────────────┘   │
└────────────────────────────────────────────────────────────┘
```

---

## 5. Tech Stack & Version Pins

| Layer | Tech | Justification / Docs |
|-------|------|----------------------|
| Browser | Chromium 130 | Stable, extension API parity |
| UI | React 18 + Vite 5 | Fast HMR, tree-shaking |
| AI runtime | `transformers.js` 2.17 | ONNX WASM, GPU via WebGPU[^?^] |
| State | Zustand 4.5 | <1 kB, no boilerplate |
| Testing | Vitest + Playwright | Same syntax as Jest |
| Linting | biome 1.5 | 2× faster than ESLint |
| Docs | VitePress 1.0 | Static, Markdown native |

---

## 6. Migration Phases

| Phase | Goal | Deliverable | ETA |
|-------|------|-------------|-----|
| 0 | Spike: run `Xenova/LaMini-Flan-T5-77M` in browser | CodePen demo | w1 |
| 1 | Scaffold side-panel, message bus, content script | PR #123 | w2 |
| 2 | Integrate HF inference endpoint + caching | PR #124 | w3 |
| 3 | Implement FR-1 (PDF summary) | PR #125 | w4 |
| 4 | Chrome extension import wizard | PR #126 | w5 |
| 5 | Agentic PoC: auto-fill checkout form | PR #127 | w6 |
| 6 | Security & privacy audit | Report | w7 |
| 7 | Public beta (dog-food internally) | Tag `v1.0-b1` | w8 |

---

## 7. Web-Search Capabilities (HF-powered)

We will expose a single `search()` function that:

1.  Builds a HF **Space** running `google-serper-api` or `serpapi`.
2.  Returns *cited* markdown (same UX as Comet).
3.  Falls back to offline `DuckDuckGo-Lite` when no network.

```ts
// packages/shared/src/search.ts
export async function search(
  query: string,
  opts?: { numResults?: number; lang?: string }
): Promise<CitedSnippets[]>
```

> Unit test must assert ≥80 % snippet relevance via BLEU score against golden set.

---

## 8. Documentation & Links (canonical)

| Topic | URL | Cite |
|-------|-----|------|
| Comet architecture deep-dive | [Medium guide](https://medium.com/@ocodigofuturo/perplexity-comet-the-ai-browser-guide-1a3739396674) |  |
| Hybrid AI design (local vs cloud) | [Remio overview](https://www.remio.ai/post/comet-browser-overview-and-its-role-in-modern-web-navigation) |  |
| transformers.js quick-start | [HF docs](https://huggingface.co/docs/transformers.js) | — |
| Chrome extension migration | [Chrome dev](https://developer.chrome.com/docs/extensions/migrating/) | — |
| Evaluation harness for summarisation | [HF spaces](https://huggingface.co/spaces/evaluate-metric/rouge) | — |

---

## 9. Repo Layout (after refactor)

```
.
├── apps
│   ├── browser/          # Chromium fork (minimal patch)
│   └── side-panel/       # React SPA (Vite)
├── packages
│   ├── shared/           # TS utils, search(), types
│   ├── content-script/   # Injected per tab
│   ├── background-sw/    # Service worker
│   └── ai-engine/        # HF inference wrappers
├── docs                  # VitePress
├── e2e                   # Playwright tests
└── tools                 # Bundle analyser, audit script
```

---

## 10. Acceptance Criteria (Beta)

*   [ ] User can press `Ctrl+Shift+H` → side-panel opens
*   [ ] Type `"summarise this page"` → ≥3-bullet summary in <2 s
*   [ ] Click `"Allow"` on mic → voice query works offline
*   [ ] Install from `.crx` → existing bookmarks & extensions preserved
*   [ ] No regressions in Core Web Vitals vs. vanilla Chromium
*   [ ] 100 % of citations in search results contain working URLs

---

## 11. Open Questions

1.  Do we ship our own 7B model or always hit HF endpoint?
2.  Opt-in telemetry schema for RLHF?
3.  Monetisation: freemium inference tokens vs. local only?

---

## 12. Next Action (assignee + date)

| Task | Who | Due |
|------|-----|-----|
| Create `phase-0` branch & spike ticket | @alice | 2025-11-14 |
| Draft data-flow diagram | @bob | 2025-11-16 |
| Book security office hours | @charlie | 2025-11-18 |

---

: Remio — "Comet Browser Overview And Its Role In Modern Web Navigation" (2025-07-15)  
: USAII — "Perplexity's Comet in Action: Real Examples of AI Browser Assistance" (2025-08-11)  
: Medium — "Perplexity Comet: The AI Browser Guide" (2025-07-10)