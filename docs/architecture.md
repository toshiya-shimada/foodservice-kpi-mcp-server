# Architecture

The codebase is intentionally split into:

- `domain/`: pure business calculations
- `tools/`: MCP-facing wrappers
- `server.py`: MCP server registration and transport startup
- `integrations/`: future optional adapters

This keeps formulas auditable and transport concerns thin.
