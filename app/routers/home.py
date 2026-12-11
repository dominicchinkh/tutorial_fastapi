from fastapi import APIRouter, Depends
from typing import Annotated

# Import application settings and the dependency function that provides them
from ..config import get_settings, Settings

# Optional authentication dependency commented out for now
# from ..dependencies import get_token_header

# Create a modular router for home-related endpoints
router = APIRouter(
    
    # All routes in this router will start with /home
    prefix="/home",
    
    # Groups these routes under "home" in the OpenAPI/Swagger UI docs
    tags=[
        "home"  
    ],
    dependencies=[
        # Router-wide dependencies (run before every endpoint in this router)
        # Depends(get_token_header)
    ],
    responses={
        # Default response documentation for 404 errors on this router
        404: {
            "description": "Not found"
        }
    },
)

# Handles GET requests to /home (or /home/ depending on trailing-slash setup)
@router.get("") 
def home(settings: Annotated[Settings, Depends(get_settings)]):
    # Injects the Settings instance via FastAPI's dependency injection system
    return {"Hello": "World"}
