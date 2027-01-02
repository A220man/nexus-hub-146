"""MCP capability router for nexus-hub-146."""

from fastapi import APIRouter

router = APIRouter(prefix="/mcp", tags=["mcp"])


@router.get("", include_in_schema=False)
async def mcp_capabilities():
    """Return MCP capability listing.

    Supports the `npx skills add` command pattern.
    Returns JSON compatible with the Official MCP Registry.
    """
    capabilities = {
        "name": "nexus-hub-146",
        "version": "0.1.0",
        "description": "3,978+ reusable AI agent skills for Claude Code, Codex, Cursor and Gemini CLI",
        "skills": [
            {
                "id": "mcp_skill_registry",
                "name": "MCP Skill Registry",
                "description": "List available agent capabilities",
                "tags": ["registry", "mcp"],
            },
            {
                "id": "skill_catalog",
                "name": "Skill Catalog",
                "description": "Discover and search available agent skills",
                "tags": ["catalog", "discovery"],
            },
        ],
    }
    return capabilities
