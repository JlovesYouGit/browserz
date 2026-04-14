# Getting Started

This guide will help you set up and run the AI Browser development environment.

## Prerequisites

- Node.js 18+ installed
- Python 3.8+ installed
- Git installed
- Chromium/Chrome browser for development

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd ai-browser
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Install Python dependencies (for AI models):
   ```bash
   pip install -r requirements.txt
   ```

## Development

### Running the Side-panel

To develop the React-based side-panel:

```bash
cd apps/side-panel
npm run dev
```

This will start the Vite development server with hot reloading.

### Building Components

To build all components:

```bash
npm run build
```

This uses Turbo to build all workspaces in the correct order.

### Running Tests

To run tests for all components:

```bash
npm run test
```

## Project Structure

```
.
├── apps
│   └── side-panel/       # React SPA (Vite)
├── packages
│   ├── shared/           # TS utils, search(), types
│   ├── content-script/   # Injected per tab
│   ├── background-sw/    # Service worker
│   └── ai-engine/        # HF inference wrappers
├── docs                  # Documentation
├── e2e                   # End-to-end tests
└── tools                 # Development tools
```

## Configuration

### Environment Variables

Create a `.env` file in the root directory:

```env
HF_TOKEN=your_huggingface_token
```

### Browser Extension Development

1. Build the extension:
   ```bash
   npm run build
   ```

2. Load the extension in Chrome:
   - Open Chrome and navigate to `chrome://extensions`
   - Enable "Developer mode"
   - Click "Load unpacked"
   - Select the `dist` directory

## Troubleshooting

### Common Issues

1. **Node.js version**: Ensure you're using Node.js 18+
2. **Python dependencies**: Make sure you're using the correct Python environment
3. **Port conflicts**: The development server runs on port 5173 by default

### Getting Help

- Check the [Architecture](./architecture.md) document
- Review the [Development Guide](./development.md)
- Open an issue on GitHub