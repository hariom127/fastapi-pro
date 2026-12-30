from fastapi import FastAPI, HTTPException, status, Depends, Header
from pydantic import BaseModel, EmailStr
from typing import Generic, TypeVar

app = FastAPI()


T = TypeVar("T")

class ApiResponse(BaseModel, Generic[T]):
    status: str = "success"
    message: str
    data: T



class Address(BaseModel):
    street: str
    city: str
    state: str
    zip_code: str

class User(BaseModel):
    id: int | None = None
    name: str
    age: int
    is_active: bool
    email: EmailStr
    address: Address


sample_users = [
    User(id=1, name="John Doe", age=30, is_active=True, email="john@example.com", address=Address(street="123 Main St", city="Anytown", state="CA", zip_code="12345")),
    User(id=2, name="Jane Smith", age=25, is_active=False, email="jane@example.com", address=Address(street="456 Oak Ave", city="Somewhere", state="NY", zip_code="67890"))
]

class UserResponse(BaseModel):
    id: int
    name: str
    age: int
   


@app.get("/")
async def main():
    return {"Hello": "World"}

@app.get("/items")
async def read_items(limit: int = 10, offset: int = 0):
    return {"Items": f"This is a list of items. with limit={limit}, offset={offset}", "limit": limit, "offset": offset}


@app.get("/items/{item_id}")
# Handler function for the GET request and also validates the path parameter item_id as an integer and the optional query parameter q as a string.
async def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "q": q}

@app.post("/users", status_code=status.HTTP_201_CREATED)
async def create_user(user: User):
    return {"User_created": user}


# @app.get("/users/{user_id}", response_model=UserResponse, status_code=status.HTTP_200_OK)
# async def get_user(user_id: int):
#     user = next((user for user in sample_users if user.id == user_id), None)
#     if user is None:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
#     return {
#         "status": "success",
#         "message": "User retrieved successfully",
#         "data": user
#     }


@app.get("/users/{user_id}", response_model=ApiResponse[UserResponse], status_code=status.HTTP_200_OK)
async def get_user(user_id: int):
    user = next((user for user in sample_users if user.id == user_id), None)
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return {
        "message": "User retrieved successfully",
        "data": user
    }

def common_logic():
    # This function can contain common logic that you want to reuse across multiple endpoints
    return "This is some common logic"

# Dependency injection example
@app.get("/dependencies")
async def read_current_user(data = Depends(common_logic)):
    return {
        "message": "Current user retrieved successfully",
        "data": data
    }  


# here alias is used to specify the name of the header parameter that should be used to extract the token value from the request headers. 
# If key is the same as the perameter name we do not need to use alias
def verify_token(token: str = Header(None, alias="authorization")):
    print(token)
    if token != "mysecrettoken":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    return {
        "user": "authenticated_user"
    }

@app.get("/profile")
def get_user_profile(user = Depends(verify_token)):
    return {
        "name": "Hariom"
    }