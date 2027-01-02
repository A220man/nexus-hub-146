# nexus-hub-146 — Ryan Vo

Current version: `1.1.0`.

> Work in progress. This checkpoint may be incomplete or fail tests. See PLAN.md and STATUS.md before use.


3,978+ reusable AI agent skills for Claude Code, Codex, Cursor and Gemini CLI.
AAS Core adds local catalog discovery, agent-owned selection and plan preview.
CLI, MCP and plugins.

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run the development server
uvicorn api.endpoints:app --reload

# Visit the API docs
# GET /               - service health check
# GET /mcp            - list MCP capabilities
```

## MCP Capability Endpoint

```
GET /mcp
```

Returns JSON compatible with the Official MCP Registry, supporting the
`npx skills add` command pattern.

## Development

- Project structure follows the plan in `PLAN.md`
- Tests located in `tests/`
- Changelog in `CHANGELOG.md`
- Feature roadmap tracked in `feature-plan.json`

Maintainer: Ryan Vo <ryandtvo@gmail.com>
