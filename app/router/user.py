from sqlmodel import select
from fastapi import APIRouter, Depends, status

from app.models.database import User
from app.models.engine import get_db
from app.schema.user import UserRequest
from app.utils.query_params import standard_params


user_router = APIRouter(tags=["Users"])


@user_router.get("/users", status_code=status.HTTP_200_OK)
def get_users(params=Depends(standard_params), db=Depends(get_db)):
    stmt = select(User)
    result = db.exec(stmt)
    users = result.all()
    return users


@user_router.post("/users", status_code=status.HTTP_201_CREATED)
def create_user(body: UserRequest, db=Depends(get_db)):
    new_user = User(name=body.name, email=body.email)
    db.add(new_user)
    db.commit()
    return {"message": "User created successfully"}
