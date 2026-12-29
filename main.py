from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Address(BaseModel):
    street: str
    city: str
    state: str
    zip_code: str
    
class User(BaseModel):
    name: str
    age: int
    is_active: bool
    email: str
    address: Address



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

@app.post("/users")
async def create_user(user: User):
    return {"User_created": user}