from fastapi import FastAPI , HTTPException,Request
from  fastapi.responses import JSONResponse

app = FastAPI()

class UserNotFoundException(Exception):
    def __init__(self,name:str):
        self.name = name

@app.exception_handler(UserNotFoundException)
def user_not_found_handler(requesr:Request,exc:UserNotFoundException):
    return JSONResponse(
        status_code= 404,
        content={"status": "error",
        "massage": f"User{exc.name} not found"}
    )

# @app.get("/user/{name}")
# def get_user(name:str):
#     if name != "Mohit":
#         raise UserNotFoundException(name)
#     return {
#         "name" : name
#     }
# @app.get("/user/{user_id}")
# def get_user(user_id: int):
#     if user_id != 1:
#         raise HTTPException(
#             status_code= 404,
#             detail = "User not Found"
#         )
#     return{
#         "id": 1 ,
#         "name":"Mohit"
#     }

