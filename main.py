

import os
from pydantic import BaseModel
import requests
from io import BytesIO
from PIL import Image
from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse


app = FastAPI()

class test(BaseModel):
    name: str
    age: int

@app.post("/user")
def create_user(user: test):
    return {"message": f"User {user.name} added", "Age": user.age}

@app.get("/")
async def read_root(id: str):
    return {"Hello from NTI": f"My id is {id}"}

@app.get("/home/123")
async def read_root(name: str):
    return {"Hello from NTI": f"I am {name} sayah"}



class ImageURL(BaseModel):
    url: str

@app.post("/image-size")
def get_image_size(data: ImageURL):
    
    response = requests.get(data.url)
    img = Image.open(BytesIO(response.content))

    
    w, h = img.size
    return {
        "width": w,
        "height": h
    }





@app.post("/upload-image")
async def upload_image(file: UploadFile = File(...)):
    
    contents = await file.read()
    img = Image.open(BytesIO(contents))

    
    w, h = img.size
    save_path = os.path.join(os.getcwd(), file.filename)
    img.save(save_path)
    return JSONResponse({
        "filename": file.filename,
        "width": w,
        "height": h
    })