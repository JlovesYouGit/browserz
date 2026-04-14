# AI Browser (Comet-style)

An AI-powered browser with Hugging Face integration, designed as a next-generation browsing experience comparable to Perplexity's Comet.

## Features

- Conversational navigation (`"Book me a table tonight"`)
- On-page context awareness (summaries, Q&A, annotations)
- Agentic task execution (forms, multi-tab workflows)
- Privacy-first hybrid AI (local small models + cloud LLM fallback)
- One-click migration for existing Chrome/Edge users

## Architecture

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

## Tech Stack

| Layer | Tech | Justification |
|-------|------|---------------|
| Browser | Chromium 130 | Stable, extension API parity |
| UI | React 18 + Vite 5 | Fast HMR, tree-shaking |
| AI runtime | `transformers.js` 2.17 | ONNX WASM, GPU via WebGPU |
| State | Zustand 4.5 | <1 kB, no boilerplate |
| Testing | Vitest + Playwright | Same syntax as Jest |

## Setup

1. Clone the repository
2. Install dependencies: `npm install`
3. Build the project: `npm run build`
4. Load the extension in Chrome/Chromium

## Documentation

See the [documentation](./docs/index.md) for more details.