from fastapi import Request, Response
from backend.config import COOKIE_NAME
from sqlalchemy.orm import Session
from backend.models import User
import uuid


def get_or_create_user(request: Request, response: Response, db:Session):

    user_id = request.cookies.get(COOKIE_NAME)

    if not user_id:

        user_id = str(uuid.uuid4())

        response.set_cookie(
            key=COOKIE_NAME,
            value=user_id,
            httponly=True,
            samesite="lax",
            max_age= 60 * 60 * 24
        )
        
        user = User(id = user_id)

        db.add(user)
        db.commit()

        
    return user_id