# AI Browser Documentation

Welcome to the documentation for the AI Browser, a next-generation browser with Hugging Face-powered AI capabilities.

## Table of Contents

- [Architecture](./architecture.md)
- [Getting Started](./getting-started.md)
- [Development Guide](./development.md)
- [API Reference](./api.md)
- [Deployment](./deployment.md)

## Overview

The AI Browser is designed to be a Chromium-based browser with integrated AI capabilities powered by Hugging Face models. It features:

- **Conversational Navigation**: Interact with the web using natural language
- **On-Page Context Awareness**: Get summaries, Q&A, and annotations
- **Agentic Task Execution**: Automate complex workflows across multiple tabs
- **Privacy-First Hybrid AI**: Local inference with cloud fallback
- **Chrome Extension Compatibility**: Migrate existing extensions seamlessly

## Key Components

1. **Chromium Shell**: The base browser engine
2. **AI Side-panel**: React-based UI for AI interactions
3. **Content Scripts**: Injected scripts for page manipulation
4. **Background Service Worker**: Coordination layer
5. **Hugging Face Inference Layer**: AI model execution

For more details, see the [Architecture](./architecture.md) document.