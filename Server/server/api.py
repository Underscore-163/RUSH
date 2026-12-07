import asyncio
import json
import os
import tempfile
from typing import Annotated
import zipremove as zipfile

import utils
if __name__=="__main__":
    log,config=asyncio.run(utils.full_setup())
else:
    log,config=asyncio.run(utils.part_setup())

import uvicorn
from fastapi import FastAPI, UploadFile, Response, Header
from fastapi.responses import FileResponse
import database
from body import AuthorisationHeaders, BaseTokenHeader, AdminAuthorisationHeaders
app = FastAPI()


@app.get("/auth")
async def reauth(username, password, client_id, base_token_header:Annotated[BaseTokenHeader,Header()]):
    base_token=base_token_header.base_token
    if base_token!=config["authentication"]["base_token"]:
        return Response(status_code=403)
    
    log.info(f"auth request from {username}")
    auth_info=await database.create_auth(username=username,
                                         password=password,
                                         client_id=client_id)
    if auth_info==1:
        return Response(status_code=401)
    elif auth_info==2:
        return Response(status_code=403)
    else:
        auth_info["Permissions"]=await database.get_user_permissions(auth_info["UserID"])
        print(auth_info)
        return auth_info

@app.get("/test")
async def test(auth_headers:Annotated[AuthorisationHeaders,Header()]):

    print(auth_headers)
    authorised=await database.check_auth(token=auth_headers.token,
                                         user_id=auth_headers.user_id,
                                         client_id=auth_headers.client_id)
    if authorised==0:
        return Response(status_code=200)
    elif authorised==1:
        return Response(status_code=401)
    elif authorised==2:
        return Response(status_code=403)
    else:
        return Response(status_code=500)

@app.get("/assignments/list")
async def send_assignment_list(auth_headers:Annotated[AuthorisationHeaders,Header()]):
    authorised = await database.check_auth(token=auth_headers.token,
                                           user_id=auth_headers.user_id,
                                           client_id=auth_headers.client_id)
    if authorised == 0:
        assignment_ids= await database.list_assignments(auth_headers.user_id)
        return Response(status_code=200, content=json.dumps(assignment_ids))
    elif authorised == 1:
        return Response(status_code=401)
    elif authorised == 2:
        return Response(status_code=403)
    else:
        return Response(status_code=500)

@app.get("/assignments",response_class=FileResponse)
async def send_assignment(assignment_id,auth_headers:Annotated[AuthorisationHeaders,Header()]):
    authorised = await database.check_auth(token=auth_headers.token,
                                           user_id=auth_headers.user_id,
                                           client_id=auth_headers.client_id)
    if authorised == 0:
        if await database.check_assigned(assignment_id,auth_headers.user_id):
            return f"data/files/assignments/{assignment_id}.rushzip"
        else:
            return Response(status_code=403)
    elif authorised == 1:
        return Response(status_code=401)
    elif authorised == 2:
        return Response(status_code=403)
    else:
        return Response(status_code=500)

@app.post("/assignments")
async def receive_assignment(files:UploadFile,auth_headers:Annotated[AuthorisationHeaders,Header()]):
    authorised = await database.check_auth(token=auth_headers.token,
                                           user_id=auth_headers.user_id,
                                           client_id=auth_headers.client_id)
    if authorised == 0:
        await database.add_assignment(assignment=files.file,creator_id=auth_headers.user_id,)
        return Response(status_code=200)
    elif authorised == 1:
        return Response(status_code=401)
    elif authorised == 2:
        return Response(status_code=403)
    else:
        return Response(status_code=500)

@app.post("/work")
async def receive_work(files:UploadFile,auth_headers:Annotated[AuthorisationHeaders,Header()]):
    authorised = await database.check_auth(token=auth_headers.token,
                                           user_id=auth_headers.user_id,
                                           client_id=auth_headers.client_id)
    if authorised == 0:
        with tempfile.NamedTemporaryFile(delete=False) as temp:
            temp.write(files.file.read())

        with zipfile.ZipFile(temp.name, "r") as work_file:
            manifest = json.loads(work_file.open("manifest.json").read())

        with zipfile.ZipFile(f"data/files/work/{manifest["assignment_id"]}.rev","a") as review_file:
            review_file.write(filename=temp.name,arcname=f"{manifest['student_id']}.work")

        os.remove(temp.name)
        return Response(status_code=200)

    elif authorised == 1:
        return Response(status_code=401)
    elif authorised == 2:
        return Response(status_code=403)
    else:
        return Response(status_code=500)

@app.get("/review/list")
async def send_review_list(auth_headers:Annotated[AuthorisationHeaders,Header()]):
    authorised = await database.check_auth(token=auth_headers.token,
                                           user_id=auth_headers.user_id,
                                           client_id=auth_headers.client_id)
    if authorised == 0:
        assignment_ids= await database.list_assignments(auth_headers.user_id)
        return Response(status_code=200, content=json.dumps(assignment_ids))
    elif authorised == 1:
        return Response(status_code=401)
    elif authorised == 2:
        return Response(status_code=403)
    else:
        return Response(status_code=500)

@app.get("/review",response_class=FileResponse)
async def send_review(assignment_id,auth_headers:Annotated[AuthorisationHeaders,Header()]):
    authorised = await database.check_auth(token=auth_headers.token,
                                           user_id=auth_headers.user_id,
                                           client_id=auth_headers.client_id)
    print(authorised)
    if authorised == 0:
        if await database.check_creator(assignment_id,auth_headers.user_id):
            if os.path.exists(f"data/files/work/{assignment_id}.rev"):
                return f"data/files/work/{assignment_id}.rev"
            else:
                return Response(status_code=204)
        else:
            return Response(status_code=403)
    elif authorised == 1:
        return Response(status_code=401)
    elif authorised == 2:
        return Response(status_code=403)
    else:
        return Response(status_code=500)

@app.post("/admin/add_user")
async def add_user(username,password,friendly_name,auth_headers:Annotated[AdminAuthorisationHeaders,Header()]):
    if (auth_headers.token_1==config["authentication"]["admin_tokens"]["token_1"]
            and
            auth_headers.token_2==config["authentication"]["admin_tokens"]["token_2"]
            and
            auth_headers.token_3==config["authentication"]["admin_tokens"]["token_3"]):
        user_id=await database.create_user(username=username,password=password,friendly_name=friendly_name,user_type="Student")
        return Response(status_code=200,content=user_id)
    else:
        return Response(status_code=403)

@app.post("/admin/add_group")
async def add_group(group_name,group_admin,auth_headers:Annotated[AdminAuthorisationHeaders,Header()]):
    if (auth_headers.token_1==config["authentication"]["admin_tokens"]["token_1"]
            and
            auth_headers.token_2==config["authentication"]["admin_tokens"]["token_2"]
            and
            auth_headers.token_3==config["authentication"]["admin_tokens"]["token_3"]):
        group_id=await database.create_group(group_name,group_admin)
        return Response(status_code=200,content=group_id)
    else:
        return Response(status_code=403)

@app.post("/admin/add_user_to_group")
async def add_group(group_id,user_id,auth_headers:Annotated[AdminAuthorisationHeaders,Header()]):
    if (auth_headers.token_1==config["authentication"]["admin_tokens"]["token_1"]
            and
            auth_headers.token_2==config["authentication"]["admin_tokens"]["token_2"]
            and
            auth_headers.token_3==config["authentication"]["admin_tokens"]["token_3"]):
        group_id=await database.add_user_to_group(user_id,group_id)
        return Response(status_code=200,content=group_id)
    else:
        return Response(status_code=403)

def start_server():
    log.info("Starting uvicorn")
    uvicorn.run("api:app",
                host=config["api"]["address"],
                port=config["api"]["port"],
                loop="asyncio",
                ssl_certfile="config/cert.pem",
                ssl_keyfile="config/key.pem",)

if __name__ == "__main__":
    start_server()