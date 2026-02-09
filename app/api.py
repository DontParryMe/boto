from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import RedirectResponse

from app.dependencies import get_url_repo
from app.url_repo import UrlRepo
from app.schemas import ShortenRequest, ShortenResponse
from app.utils import generate_code

router = APIRouter()


@router.post("/shorten", response_model=ShortenResponse)
def shorten_url(
    request: ShortenRequest,
    repo: UrlRepo = Depends(get_url_repo),
):
    code = generate_code()
    if not code:
        raise HTTPException(
            status_code=500,
            detail="Could not generate unique code",
        )

    repo.create(code=code, original_url=request.url)

    return ShortenResponse(short_url=f"http://localhost:8000/{code}")


@router.get("/{code}")
def redirect(
    code: str,
    repo: UrlRepo = Depends(get_url_repo),
):
    original_url = repo.get_by_code(code)

    if not original_url:
        raise HTTPException(status_code=404, detail="URL not found")

    return RedirectResponse(url=original_url, status_code=307)
