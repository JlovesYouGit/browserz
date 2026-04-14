# Migration Guide: From Advanced Browser to AI Browser

This guide explains how to migrate from the previous Advanced Information Aggregation Browser to the new AI Browser with Hugging Face integration.

## Overview of Changes

### Architecture Changes

**Before:**
- Monolithic Python application
- Electron-based frontend
- FastAPI backend
- Local Hugging Face models

**After:**
- Modular monorepo structure
- Chrome extension architecture
- React-based side-panel
- Hugging Face transformers.js for browser inference
- Service worker and content script architecture

### Key Improvements

1. **Browser Integration**: Now works as a Chrome extension rather than a standalone browser
2. **Performance**: Better resource management with service workers
3. **Privacy**: More granular control over data collection
4. **Extensibility**: Easier to add new features and integrations
5. **User Experience**: Modern UI with React and Vite

## Migration Steps

### 1. Project Structure

The project has been reorganized into a monorepo:

```
Old Structure:
.
├── browser/
├── api.py
├── main.js
├── frontend.html
└── requirements.txt

New Structure:
.
├── apps/
│   └── side-panel/
├── packages/
│   ├── shared/
│   ├── content-script/
│   ├── background-sw/
│   └── ai-engine/
├── docs/
├── e2e/
└── tools/
```

### 2. Dependency Management

**Before:**
- Python dependencies in `requirements.txt`
- Node.js dependencies in `package.json`

**After:**
- Workspace-based dependency management
- Shared packages for common utilities
- Separate package.json for each component

### 3. AI Model Integration

**Before:**
- Python-based Hugging Face Transformers
- Models run on the backend

**After:**
- JavaScript-based transformers.js
- Models run in the browser
- Cloud fallback for complex tasks

### 4. UI Framework

**Before:**
- Static HTML/CSS/JavaScript
- Electron wrapper

**After:**
- React with Vite
- Hot module replacement
- Component-based architecture

### 5. Communication Patterns

**Before:**
- Direct Python function calls
- FastAPI REST endpoints

**After:**
- Chrome extension message passing
- Service worker coordination
- Content script injection

## Code Migration

### Python to JavaScript

Key components have been migrated from Python to JavaScript:

| Python Component | JavaScript Equivalent | Notes |
|------------------|----------------------|-------|
| `browser.ai.models.ModelManager` | `@ai-browser/ai-engine` | Uses transformers.js |
| `browser.ai.agent.AgenticProcessor` | `@ai-browser/ai-engine` | Browser-compatible |
| `browser.core.browser_engine.BrowserEngine` | Chrome Extension APIs | Uses browser APIs |
| `browser.verification.fact_checker.FactChecker` | Client-side validation | Runs in browser |

### API Changes

**Before:**
```python
# Python API
result = browser.search_and_research("quantum computing")
```

**After:**
```javascript
// JavaScript API
const results = await aiEngine.searchWeb("quantum computing")
```

### Data Flow

**Before:**
```
Frontend → FastAPI → Python AI → Browser Engine → Frontend
```

**After:**
```
Side-panel → Background SW → Content Script → transformers.js → Side-panel
```

## Configuration Changes

### Environment Variables

**Before:**
```
HF_TOKEN=your_token
TOR_ENABLED=true
```

**After:**
```
HF_TOKEN=your_token
```

### Extension Manifest

The new Chrome extension uses Manifest V3:

```json
{
  "manifest_version": 3,
  "name": "AI Browser",
  "version": "1.0.0",
  "permissions": ["activeTab", "scripting", "storage"]
}
```

## Testing Migration

### Unit Tests

**Before:**
- Python unittest
- Tests in `browser_test.py`, `simple_test.py`

**After:**
- Vitest for JavaScript components
- Tests colocated with components

### End-to-End Tests

**Before:**
- Manual testing
- Basic Python scripts

**After:**
- Playwright for browser automation
- Comprehensive test suite in `e2e/`

## Deployment Changes

### Build Process

**Before:**
- Python packaging
- Electron build process

**After:**
- Turbo for monorepo builds
- Vite for React app
- Webpack for extension components

### Distribution

**Before:**
- Standalone Electron app
- Windows/macOS/Linux installers

**After:**
- Chrome Web Store extension
- Cross-platform browser support

## Backward Compatibility

### Data Migration

User data from the old browser can be migrated:

1. Export bookmarks from old browser
2. Import bookmarks in Chrome/Chromium
3. Extension will automatically index content

### Settings Migration

Settings migration is handled through:

1. Export settings from old browser
2. Import through extension options page
3. Automatic cloud sync (if enabled)

## Troubleshooting

### Common Issues

1. **Missing Dependencies**: Run `npm install` in root directory
2. **Build Errors**: Clear node_modules and reinstall
3. **Extension Loading**: Ensure developer mode is enabled in Chrome
4. **AI Models**: Check Hugging Face token in environment variables

### Performance Issues

1. **Slow Loading**: Enable browser caching
2. **Memory Usage**: Monitor background service worker
3. **Model Size**: Use quantized models for better performance

## Getting Help

For migration assistance:
1. Check the [documentation](./docs/index.md)
2. Review the [development guide](./docs/development.md)
3. Open an issue on GitHub
4. Contact the development team