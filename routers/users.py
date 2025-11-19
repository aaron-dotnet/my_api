from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

##  FastAPI app (instance)
router: APIRouter = APIRouter(prefix="/user",
                              tags=["Users"],
                              responses={404: {"message":"No Found :)"},})

## Class User
class User(BaseModel):
    id: int
    name: str
    surname: str
    url: str
    age: int


## list of users As User type
users_list: list = [
    User(id=1, name="Aaron", surname="Reyes", url="https://google.com", age=24),
    User(id=2, name="Brayan", surname="Zapata", url="https://facebook.com", age=37),
    User(id=3, name="Carolina", surname="Torres", url="https://youtube.com", age=46),
]


## json all users (manual)
@router.get("/allmanual", response_model=list[User])
async def usersjson():
    return [
        {
            "id": 1,
            "name": "aaron",
            "surname": "reyes",
            "url": "https://google.com",
            "age": 24,
        },
        {
            "id": 2,
            "name": "rey",
            "surname": "dominguez",
            "url": "https://facebook.com",
            "age": 21,
        },
        {
            "id": 3,
            "name": "male",
            "surname": "rivas",
            "url": "https://youtube.com",
            "age": 40,
        },
    ]


## json all users
@router.get("/all", response_model=list[User])
async def users():
    return users_list


## Path
# /user/1
@router.get("/{id}", response_model=User)
async def user(id: int):
    users = filter(lambda user:user.id==id,users_list)
    try:
        return list(users)[0]
    except:
        return {"error": "User not found"}


## Query
# /user/?id=1
@router.get("/", response_model=User | dict)
async def user(id: int):
    return search_user(id)


@router.post("/", response_model=User, status_code=201)
async def user(user: User):
    if type(search_user(user.id)) == User:
        raise HTTPException(status_code=204, detail="User already exist")  # 409
        # return {"error": "User already exist"}

    users_list.append(user)
    return user
    # return


@router.put("/")
async def user(user: User):
    found = False
    for index, usr in enumerate(users_list):
        if usr.id != user.id:
            continue
        users_list[index] = user
        found = True
        return user
        # return

    if not found:
        return {"error": "User not found"}


@router.delete("/{id}", response_model=dict[str, str])
async def user(id: int):
    deleted = False

    for index, usr in enumerate(users_list):
        if usr.id != id:
            continue
        del users_list[index]
        deleted = True
        return {"Success": "User deleted"}

    if not deleted:
        return {"error": "User not deleted"}

# --- AUX FUNCTIONS ---
def search_user(id: int) -> User | dict:
    users = filter(lambda user: user.id == id, users_list)
    try:
        return list(users)[0]
    except:
        return {"error": "User not found"}
