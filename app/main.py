
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.core.exceptions import NotFoundError, ConflictError
from app.routers import employee_router, asset_router, assignment_router

app = FastAPI(
    title="IT Asset Management API",
    description="Backend API for managing company IT assets",
    version="1.0.0"
)

app.include_router(employee_router.router)
app.include_router(asset_router.router)
app.include_router(assignment_router.router)


@app.exception_handler(NotFoundError)
def handle_not_found(request: Request, exc: NotFoundError):
    return JSONResponse(status_code=404, content={"detail": str(exc)})


@app.exception_handler(ConflictError)
def handle_conflict(request: Request, exc: ConflictError):
    return JSONResponse(status_code=409, content={"detail": str(exc)})


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "IT Asset Management API"
    }
