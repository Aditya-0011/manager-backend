# from fastapi import HTTPException
# from bcrypt import checkpw
#
# from configs.pg import get_db
# from schemas.auth import Login_Schema
# from models.user import User
#
#
# class AuthController:
#     def __init__(self):
#         self.db = next(get_db())
#
#     def login(self, data: Login_Schema) -> str:
#         user = self.db.query(User).filter(User.email == data.email).first()
#         if not user:
#             raise HTTPException(status_code=404, detail="User not found")
#         if not checkpw(data.password.encode('utf-8'), user.password.encode('utf-8')):
#             raise HTTPException(status_code=401, detail="Invalid password")
#
#         return user.name

from fastapi import HTTPException
from bcrypt import hashpw, checkpw, gensalt

from utils.auth import create_access_token
from configs.mongo import MongoClient
from schemas.auth import LoginSchema


class AuthController:
    def __init__(self):
        self.mongo = MongoClient()

    async def login(self, data: LoginSchema) -> dict[str, str]:
        try:
            users_collection = self.mongo.get_collection("users")
            if await users_collection.count_documents({}) == 0:
                await users_collection.insert_one(
                    {
                        "email": data.email,
                        "password": hashpw(
                            data.password.encode(), gensalt(rounds=12)
                        ).decode(),
                    }
                )
                return {
                    "message": "User created successfully",
                    "token": create_access_token(data.email),
                }
            if not (user := await users_collection.find_one({"email": data.email})):
                raise HTTPException(status_code=404, detail="User not found")
            if not checkpw(data.password.encode(), user["password"].encode()):
                raise HTTPException(status_code=401, detail="Invalid password")
            return {
                "message": "Login successful",
                "token": create_access_token(data.email),
            }
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"An error occurred while logging: {e}",
            ) from e
