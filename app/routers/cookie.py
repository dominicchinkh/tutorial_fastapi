from fastapi import APIRouter, Cookie, Depends, Response
from pydantic import BaseModel
from typing import Annotated

# from ..dependencies import get_token_header

router = APIRouter(
    prefix="/cookie",
    tags=[
        "cookie"
    ],
    dependencies=[
        # Depends(get_token_header)
    ],
    responses={
        404: {
            "description": "Not found"
        }
    },
)

#--------
# Cookie

# In FastAPI, `ads_id: Annotated[str | None, Cookie()] = None` tells FastAPI to
# read an HTTP cookie named `ads_id` from the incoming request, validate it as a
# string (or `None` if absent), and pass it into `read_cookie_item`.
#
# How Each Piece Works:
#
# - `Cookie()`: Tells FastAPI where to look for the value—inside the `Cookie`
#   HTTP header rather than query parameters (`?ads_id=...`), path parameters, or
#   the request body. By default, the cookie name matches the parameter name
#   (`ads_id`).
#
# - `str | None`: Declares the expected Python type. `str` means FastAPI expects
#   a string value, and `| None` means the cookie is optional.

# Most modern browsers treat Cookie as a forbidden/restricted request header in 
# fetch(), meaning Swagger UI's "Try it out" input for Cookie frequently doesn't 
# reach your server even when the curl preview shows it

# Test with real curl
# curl -i -X GET 'http://localhost:8000/cookie/item' -H 'Cookie: ads_id=myid'

@router.get("/item")
async def read_cookie_item(ads_id: Annotated[str | None, Cookie()] = None):
    return {"ads_id": ads_id}

class Cookies(BaseModel):
    model_config = {"extra": "forbid"} # Forbid any extra fields
    
    session_id: str
    facebook_tracker: str | None = None
    google_tracker: str | None = None

# Test with real curl
# curl -i -X GET 'http://localhost:8000/cookie/item/model' \
#  -H 'Cookie: session_id=1; facebook_tracker=2; google_tracker=3'

@router.get("/item/model")
async def read_cookie_item_with_model(cookies: Annotated[Cookies, Cookie()]):
    return cookies

# Response Cookies

@router.post("")
def create_cookie(response: Response):
    response.set_cookie(key="session", value="fake-cookie-session-value")
    return {"message": "Come to the dark side, we have cookies"}
