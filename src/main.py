from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.utils import get_openapi

from src.routers import users, centers, packages, bookings, reports
from src.database import Base, engine

# -------------------------------------------------
# Create tables
# -------------------------------------------------
Base.metadata.create_all(bind=engine)

# -------------------------------------------------
# App initialization
# -------------------------------------------------
app = FastAPI(
    title="Cloud Medical Diagnostics System",
    description="Backend API for medical diagnostics booking platform",
    version="1.0.0"
)

# -------------------------------------------------
# CORS Middleware
# -------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------------------------
# Include Routers (JWT depends on users router)
# -------------------------------------------------
app.include_router(users.router)     
app.include_router(centers.router)
app.include_router(packages.router)
app.include_router(bookings.router)
app.include_router(reports.router)

# -------------------------------------------------
# Custom OpenAPI (UNCHANGED)
# -------------------------------------------------
def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema

    openapi_schema = get_openapi(
        title="Cloud Medical Diagnostics System",
        version="1.0.0",
        description="Cloud-based medical diagnostics booking platform",
        routes=app.routes,
    )

    openapi_schema["info"]["x-logo"] = {
        "url": "https://fastapi.tiangolo.com/img/logo-margin/logo-teal.png"
    }

    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi

# -------------------------------------------------
# Root endpoint
# -------------------------------------------------
@app.get("/")
def root():
    return {
        "message": "Cloud Medical Diagnostics System API",
        "docs": "/docs"
    }

# -------------------------------------------------
# Run server
# -------------------------------------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
