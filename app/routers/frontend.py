from fastapi import APIRouter

router = APIRouter()

#----------
# Frontend

# This file configures FastAPI to serve a built static frontend (such as a
# React, Vue, Svelte, or Vite build) from the `dist` folder.
#
# What Each Part Does:
# - `router = APIRouter()`: Creates a router that you can include into your main
#   `FastAPI` app (using `app.include_router(router)`).
#
# - `router.frontend("/", directory="dist", fallback="auto")`: Serves static
#   files from the `dist` directory starting at `/`. Normal FastAPI path
#   operations/API routes are checked first, and frontend files are only checked
#   when no regular route matches.
#
# - `fallback="auto"`: For browser HTML navigation requests (`GET`/`HEAD`
#   accepting HTML) to paths that don't match a real file - like a client-side
#   route such as `/dashboard` - FastAPI automatically falls back to serving
#   `index.html` (or `404.html` if configured that way) so the frontend router
#   can handle the route, while missing asset files like `.js` or `.css` still
#   return `404`.

router.frontend(
    "/", 
    directory="dist", 
    
    # If there is an index.html file, missing browser navigation paths serve index.html
    fallback="auto"
)
