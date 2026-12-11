from collections.abc import AsyncIterable, Iterable
from fastapi import APIRouter, Depends

# from ..dependencies import get_token_header
from ..models.item import Item

router = APIRouter(
    prefix="/json-lines",
    tags=[
        "json lines"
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

items = [
    Item(name="Plumb",      description="A multi-purpose household device."),
    Item(name="Portal Gun", description="A portal opening device."),
    Item(name="Mee Box",    description="A box that summons a Mee."),
]

# Test with curl:
# curl -N -X GET 'http://localhost:8000/json-lines/items/stream'

# Note: -N (--no-buffer): Disables output buffering in curl so you see each JSON 
# line immediately as the server yields it

@router.get("/items/stream")
async def stream_items() -> AsyncIterable[Item]:
    for item in items:
        yield item

# Test with curl:
# curl -N -X GET 'http://localhost:8000/json-lines/items/stream-no-async'

@router.get("/items/stream-no-async")
def stream_items_in_sync() -> Iterable[Item]:
    for item in items:
        yield item
