# Development Guide

This guide covers the development practices and workflows for the AI Browser project.

## Technology Stack

| Layer | Tech | Justification / Docs |
|-------|------|----------------------|
| Browser | Chromium 130 | Stable, extension API parity |
| UI | React 18 + Vite 5 | Fast HMR, tree-shaking |
| AI runtime | `transformers.js` 2.17 | ONNX WASM, GPU via WebGPU |
| State | Zustand 4.5 | <1 kB, no boilerplate |
| Testing | Vitest + Playwright | Same syntax as Jest |
| Linting | biome 1.5 | 2× faster than ESLint |
| Docs | VitePress 1.0 | Static, Markdown native |

## Code Structure

### Monorepo Organization

We use a monorepo structure with the following workspaces:

- `apps/*` - Complete applications
- `packages/*` - Shared libraries and components

### Package Dependencies

```
@ai-browser/shared
├── Used by all other packages
└── Contains types and utilities

@ai-browser/ai-engine
├── Depends on @ai-browser/shared
└── Provides AI capabilities

@ai-browser/content-script
├── Depends on @ai-browser/shared
└── Runs in web page context

@ai-browser/background-sw
├── Depends on @ai-browser/shared
└── Runs in extension background

@ai-browser/side-panel
├── Depends on @ai-browser/shared
├── Depends on @ai-browser/ai-engine
└── React application
```

## Development Workflow

### Branching Strategy

We follow GitHub Flow:

1. Create a feature branch from `main`
2. Develop and commit changes
3. Open a Pull Request
4. Review and merge to `main`

### Commit Messages

Follow conventional commits:

```
type(scope): description

body (optional)

footer (optional)
```

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Code style changes
- `refactor`: Code refactoring
- `test`: Test changes
- `chore`: Maintenance

### Code Reviews

All changes must be reviewed before merging:

1. Open a Pull Request
2. Request review from team members
3. Address feedback
4. Merge after approval

## Testing

### Unit Tests

Run with:

```bash
npm run test
```

### End-to-End Tests

Located in `e2e/` directory:

```bash
npm run test:e2e
```

### Testing AI Components

AI components should be tested with:

1. Mock data for local development
2. Real model inference in CI
3. Performance benchmarks

## AI Model Integration

### Local Models

For browser-based inference:

1. Use quantized models for performance
2. Cache models in IndexedDB
3. Provide progress feedback during downloads

### Cloud Fallback

For complex tasks:

1. Use Hugging Face Inference API
2. Implement retry logic
3. Handle rate limiting gracefully

### Model Selection

Choose models based on:

1. Task requirements
2. Performance constraints
3. Accuracy needs
4. Licensing

## Performance Considerations

### Bundle Size

- Use tree-shaking
- Code-split by route/component
- Lazy-load non-critical features
- Monitor with webpack-bundle-analyzer

### Runtime Performance

- Minimize DOM manipulations
- Use React.memo for components
- Implement virtual scrolling for lists
- Cache expensive computations

### AI Performance

- Use Web Workers for heavy AI tasks
- Implement progressive results
- Provide cancellation capabilities
- Cache results appropriately

## Security

### Content Security

- Sanitize all user inputs
- Use CSP headers
- Validate all API responses
- Implement proper error handling

### Privacy

- Minimize data collection
- Implement opt-in telemetry
- Encrypt sensitive data
- Provide clear privacy controls

## Accessibility

Follow WCAG 2.2 AA guidelines:

- Proper semantic HTML
- Keyboard navigation
- Screen reader support
- Color contrast ratios
- Focus management

## Browser Compatibility

Support:
- Chrome/Chromium 130+
- Firefox (secondary)
- Edge (secondary)

## Continuous Integration

CI pipeline includes:
- Code linting
- Unit tests
- Type checking
- Build verification
- Security scanning

## Deployment

### Versioning

Follow semantic versioning:
- MAJOR: Breaking changes
- MINOR: New features
- PATCH: Bug fixes

### Release Process

1. Update version in package.json
2. Create release branch
3. Run full test suite
4. Create GitHub release
5. Publish to Chrome Web Store