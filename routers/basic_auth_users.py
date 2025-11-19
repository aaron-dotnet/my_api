from fastapi import FastAPI, Depends, HTTPException, status
from pydantic import BaseModel
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

# OAuth2PasswordBearer, va a encargar de gestionar la auth. (usuario y contraseña)
# OAuth2PasswordRequestForm, la forma en la que se ve a enviar estos datros a el backend.

app : FastAPI = FastAPI()
oauth2 = OAuth2PasswordBearer(tokenUrl="login")


## Class User
class User(BaseModel):
    username: str
    fullname: str
    email: str
    disabled: bool

class UserDB(User):
    password: str

# Simulación base de datos
users_db = {
    "aaron": {
        "username": "aaron",
        "fullname": "Aaron Reyes",
        "email": "aaron@example.com",
        "disabled": False,
        "password": "123456"
    },
    "brayan": {
        "username": "brayan",
        "fullname": "Brayan Zapata",
        "email": "brayan@example.com",
        "disabled": True,
        "password": "654321"
    },
    "catherine": {
        "username": "catherine",
        "fullname": "Catherine Johnson",
        "email": "catherine@example.com",
        "disabled": False,
        "password": "qwerty"
    }
}

def search_user(username: str) -> UserDB:
    if username in users_db:
        return User(**users_db[username])

def search_user_db(username: str) -> UserDB:
    if username in users_db:
        return UserDB(**users_db[username])
    
# aux
async def current_user(token: str = Depends(oauth2)):
    usr: User = search_user(token)
    if not usr:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not valid auth credentials.",
            headers={"WWW-Authenticate*": "Bearer"})
    
    if usr.disabled == True:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User disabled"
        )
     
    return usr


@app.post("/login", response_model=dict[str,str])
async def login(form: OAuth2PasswordRequestForm = Depends()):
    usr_db: dict = users_db.get(form.username)
    if not usr_db:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username is not correct")

    user: UserDB = search_user_db(form.username)    
    if not form.password == user.password:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Wrong password")
    
    return {"access_token": user.username, "token_type":"bearer"}

@app.get("/users/me", response_model=User)
async def me(user: User = Depends(current_user)):
    return user