from auth.hashing import hash_password, verify_password
from model.user import User
from config.database import user_collections
from fastapi import APIRouter, HTTPException, status
from auth.jwt_handler import create_access_token,decode_access_token

endpoints = APIRouter()

@endpoints.post("/register")
def register_user(user: User):
    # Check if the user already exists
    existing_user = user_collections.find_one({"email": user.email})
    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")

    # Hash the password before storing it
    hashed_password = hash_password(user.password)
    user_dict = user.model_dump()
    user_dict["password"] = hashed_password

    # Insert the new user into the database
    result = user_collections.insert_one(user_dict)
    return {"status": "success", "message": "User registered successfully!", "user_id": str(result.inserted_id)}

@endpoints.post("/login")
def login(user: User):

    db_user = user_collections.find_one(
        {
            "email": user.email
        }
    )

    if db_user is None:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid Email"
        )

    if not verify_password(
        user.password,
        db_user["password"]
    ):

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid Password"
        )

    access_token = create_access_token(
        {
            "sub": db_user["email"]
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }