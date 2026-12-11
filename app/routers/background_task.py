from fastapi import APIRouter, BackgroundTasks, Depends
from typing import Annotated

# Optional router-wide authentication dependency commented out
# from ..dependencies import get_token_header

# Router grouping background-task endpoints under /background-task
router = APIRouter(
    prefix="/background-task",
    
    # Groups endpoints under "background task" in API docs
    tags=[
        "background task"  
    ],
    dependencies=[
        # Router-wide dependencies (run before every route in this router)
        # Depends(get_token_header)
    ],
    responses={
        # Default 404 response schema documented for routes in this router
        404: {
            "description": "Not found"
        }
    },
)

def write_notification(email: str, message=""):
    # Opens log.txt in write mode ("w"), overwriting previous contents
    with open("log.txt", mode="w") as email_file:
        content = f"notification for {email}: {message}"
        email_file.write(content)

# Here, `async def` is not strictly required - both endpoints only queue a task
# and return a small dictionary, so `def` would work just as well.
#
# Using `async def` makes sense when:
#
# - You await non-blocking I/O inside the handler: For example, awaiting an
#   async database call, an `httpx.AsyncClient` request, or checking permissions
#   asynchronously before scheduling the background task.
#
# - Your team standardizes on `async def`: Many FastAPI codebases use `async def`
#   for route handlers by default so any endpoint can easily `await` async helpers
#   later without changing its signature.

@router.post("/notification/{email}")
async def send_notification(email: str, background_tasks: BackgroundTasks):
    # Schedules write_notification to run after the HTTP response is sent
    background_tasks.add_task(write_notification, email, message="some notification")
    return {"message": "Notification sent in the background"}

# --- With dependency injection ---

def write_log(message: str):
    # Opens log.txt in append mode ("a") so entries accumulate instead of overwriting
    with open("log.txt", mode="a") as log:
        log.write(message)

def get_query(background_tasks: BackgroundTasks, q: str | None = None):
    # FastAPI injects the same BackgroundTasks instance into both the dependency and route
    if q:
        message = f"found query: {q}\n"
        # Queues a log task when optional query param `q` is provided
        background_tasks.add_task(write_log, message)
    return q

@router.post("/notification-with-dependency/{email}")
async def send_notification_with_dependency(
    email: str, background_tasks: BackgroundTasks, q: Annotated[str, Depends(get_query)]
):
    # Queues a second log task after any task added inside `get_query`
    message = f"message to {email}\n"
    background_tasks.add_task(write_log, message)
    return {"message": "Message sent"}
