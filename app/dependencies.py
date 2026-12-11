from typing import Annotated

from fastapi import Header, HTTPException

# Dependency that validates a custom "X-Token" HTTP request header
async def get_token_header(x_token: Annotated[str, Header()]):
    # FastAPI maps the snake_case parameter `x_token` to the `X-Token` HTTP header
    if x_token != "fake-super-secret-token":
        # Reject the request with HTTP 400 Bad Request if the token does not match
        raise HTTPException(status_code=400, detail="X-Token header invalid")

# Dependency that validates a `token` query parameter (e.g., ?token=jessica)
async def get_query_token(token: str):
    # Reject the request with HTTP 400 Bad Request if the query token is wrong or missing
    if token != "jessica":
        raise HTTPException(status_code=400, detail="No Jessica token provided")
