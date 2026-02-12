from fastapi import FastAPI
from fastapi.responses import RedirectResponse
import uvicorn
import webbrowser

app = FastAPI(
    title="API",
    version="1.0.0",
    description="Simple FastAPI service with Swagger UI for testing endpoints.",
    openapi_url="/openapi.json",
    docs_url="/swagger",  # Swagger UI
    redoc_url="/redoc",
)


@app.get(
    "/",
    include_in_schema=False,
)
def root() -> RedirectResponse:
    """
    Redirect the browser from the API root to the Swagger UI.
    """
    return RedirectResponse(url="/swagger")


if __name__ == "__main__":
    # Start the API and automatically open Swagger UI in the browser
    url = "http://127.0.0.1:8000/swagger"
    webbrowser.open(url)
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)


@app.get(
    "/health",
    summary="Health check",
    description="Returns API health status. Useful for monitoring and load balancers.",
)
def health_check():
    return {"status": "healthy"}
