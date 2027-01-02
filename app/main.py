from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy import select, text, update
from sqlalchemy.orm import Session

from app.codes import generate_code
from app.config import settings
from app.db import get_session
from app.models import Link
from app.schemas import LinkCreate, LinkRead

app = FastAPI(title="Shortlinks", version=settings.app_version)

SessionDep = Annotated[Session, Depends(get_session)]


@app.get("/health")
def health(session: SessionDep) -> dict[str, str]:
    """Перевіряє БД і показує, яка саме версія зараз запущена."""
    session.execute(text("SELECT 1"))
    return {
        "status": "ok",
        "env": settings.app_env,
        "version": settings.app_version,
    }


@app.post("/links", response_model=LinkRead, status_code=201)
def create_link(payload: LinkCreate, session: SessionDep) -> Link:
    link = Link(code=generate_code(), url=str(payload.url), author=payload.author)
    session.add(link)
    session.commit()
    session.refresh(link)
    return link


@app.get("/links/{code}", response_model=LinkRead)
def read_link(code: str, session: SessionDep) -> Link:
    link = session.scalar(select(Link).where(Link.code == code))
    if link is None:
        raise HTTPException(status_code=404, detail="Link not found")
    return link


@app.get("/{code}")
def follow_link(code: str, session: SessionDep) -> RedirectResponse:
    # Збільшуємо лічильник одним запитом, щоб не губити одночасні кліки
    url = session.scalar(
        update(Link)
        .where(Link.code == code)
        .values(clicks=Link.clicks + 1)
        .returning(Link.url)
    )
    if url is None:
        raise HTTPException(status_code=404, detail="Link not found")
    session.commit()
    return RedirectResponse(url, status_code=307)
