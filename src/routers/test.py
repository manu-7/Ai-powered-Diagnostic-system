from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def backend_status():
    return {
        "message": "Backend API is running",
        "modulesCompleted": [
            "Database Schema Prepared",
            "Backend Project Initialized",
            "API Planning Completed"
        ]
    }
