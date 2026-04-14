# Architecture

## High-Level Overview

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

## Component Details

### Chromium Shell
The base browser engine based on Chromium 130, providing:
- Standard web browsing capabilities
- Extension API compatibility
- Performance optimizations

### AI Side-panel
A React+Vite application that provides:
- Natural language interface
- Search and research capabilities
- Task automation controls
- Results visualization

### Content Scripts
JavaScript modules injected into web pages that:
- Extract page content
- Manipulate DOM elements
- Highlight relevant information
- Communicate with background service worker

### Background Service Worker
The coordination layer that:
- Manages message passing between components
- Handles extension lifecycle events
- Coordinates multi-tab operations
- Interfaces with the AI engine

### Hugging Face Inference Layer
The AI processing component that:
- Runs local models using transformers.js
- Connects to Hugging Face inference endpoints
- Caches results for performance
- Manages personal knowledge graph

## Data Flow

1. User interacts with side-panel via natural language
2. Background service worker processes requests
3. Content scripts extract relevant page context
4. AI engine processes information using Hugging Face models
5. Results are returned to side-panel for visualization
6. User can trigger actions that modify web pages via content scripts

## Communication Patterns

- **Side-panel ↔ Background SW**: Message passing via Chrome extension APIs
- **Background SW ↔ Content Script**: Message passing via Chrome extension APIs
- **All Components ↔ AI Engine**: Direct function calls
- **AI Engine ↔ Hugging Face**: REST API calls or local model execution