import random
import string

from sqlalchemy.orm import Session

from models import URL


def generate_code():

    return "".join(
        random.choices(
            string.ascii_letters + string.digits,
            k=6
        )
    )


def create_url(
    db: Session,
    url: str
):

    code = generate_code()

    item = URL(
        original_url=url,
        short_code=code
    )

    db.add(item)

    db.commit()

    db.refresh(item)

    return item


def get_url(
    db: Session,
    code: str
):

    return db.query(URL).filter(
        URL.short_code == code
    ).first()