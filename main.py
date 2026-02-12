from fastapi import FastAPI

app = FastAPI(
    title="API",
    version="1.0.0",
    description="Use **Swagger UI** below to try the endpoints. Click an endpoint, then **Try it out** → **Execute**.",
    docs_url="/docs",  # Swagger UI
    redoc_url="/redoc",
)


@app.get(
    "/",
    summary="Root",
    description="Returns a welcome message. Use this to verify the API is running.",
)
def read_root():
    return {"message": "Hello, World!"}


@app.get(
    "/health",
    summary="Health check",
    description="Returns API health status. Useful for monitoring and load balancers.",
)
def health_check():
    return {"status": "healthy"}
