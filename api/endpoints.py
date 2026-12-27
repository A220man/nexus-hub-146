"""nexus-hub-146 main FastAPI application endpoints."""

from fastapi import FastAPI

app = FastAPI(
    title="nexus-hub-146",
    version="0.1.0",
    description="3,978+ reusable AI agent skills for Claude Code, Codex, Cursor and Gemini CLI",
)


@app.get("/", include_in_schema=False)
async def root():
    """Root endpoint returning service info."""
    return {
        "name": "nexus-hub-146",
        "version": "0.1.0",
        "status": "operational",
    }


app.include_router(
    __import__("api.router", fromlist=["router"]).router,
)
