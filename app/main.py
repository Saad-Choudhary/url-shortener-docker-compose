from fastapi import FastAPI
from fastapi import Depends
from fastapi import HTTPException
from fastapi.responses import RedirectResponse

from sqlalchemy.orm import Session

from database import (
    engine,
    Base,
    get_db
)

from schemas import URLCreate

from crud import (
    create_url,
    get_url
)

Base.metadata.create_all(
    bind=engine
)

app = FastAPI()


@app.get("/")
def health():

    return {
        "status": "running"
    }


@app.post("/shorten")
def shorten(
    payload: URLCreate,
    db: Session = Depends(get_db)
):

    result = create_url(
        db,
        payload.url
    )

    return {
        "short_code": result.short_code,
        "original_url": result.original_url
    }


@app.get("/{code}")
def redirect(
    code: str,
    db: Session = Depends(get_db)
):

    result = get_url(
        db,
        code
    )

    if not result:

        raise HTTPException(
            status_code=404,
            detail="not found"
        )

    return RedirectResponse(
        result.original_url
    )