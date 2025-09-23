from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
from pathlib import Path
from fastapi.responses import HTMLResponse

app = FastAPI(
    title="REST API",
    description="A FastAPI app using JSON as a database, demonstrating GET, POST, PUT, DELETE and HTML response.",
    version="1.0.0"
)

DATA_FILE = Path(__file__).parent / "data.json"

def read_data():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except Exception as e:
        print("Error reading JSON file:", e)
        return {"assets": []}

def write_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

class Asset(BaseModel):
    code: int
    name: str
    message: str
    image_url: str = None

@app.get("/api", response_model=list[Asset])
def list_Assets():
    data = read_data()
    return data["assets"]

@app.get("/api/{code}", response_model=Asset)
def get_Asset(code: int):
    data = read_data()
    for asset in data["assets"]:
        if asset["code"] == code:
            return asset
    raise HTTPException(status_code=404, detail="Asset not found")

@app.post("/api", response_model=Asset)
def add_asset(asset: Asset):
    data = read_data()
    if any(a["code"] == asset.code for a in data["assets"]):
        raise HTTPException(status_code=400, detail="Code already exists")
    data["assets"].append(asset.dict())
    write_data(data)
    return asset

@app.put("/api/{code}", response_model=Asset)
def update_asset(code: int, asset: Asset):
    data = read_data()
    for idx, a in enumerate(data["assets"]):
        if a["code"] == code:
            data["assets"][idx] = asset.dict()
            write_data(data)
            return asset
    raise HTTPException(status_code=404, detail="Asset not found")

@app.delete("/api/{code}")
def delete_asset(code: int):
    data = read_data()
    for idx, a in enumerate(data["assets"]):
        if a["code"] == code:
            deleted = data["assets"].pop(idx)
            write_data(data)
            return {"deleted": deleted}
    raise HTTPException(status_code=404, detail="Asset not found")

@app.get("/api/{code}/image", response_class=HTMLResponse)
def show_image(code: int):
    data = read_data()
    for asset in data["assets"]:
        if asset["code"] == code and asset.get("image_url"):
            return f"""
            <html>
              <head><title>{asset['name']}</title></head>
              <body style='text-align:center; font-family:sans-serif;'>
                <h1>{asset['name']} ({asset['code']})</h1>
                <p>{asset['message']}</p>
                <img src="{asset['image_url']}" alt="asset image" style="max-width:80%; height:auto;" />
              </body>
            </html>
            """
    raise HTTPException(status_code=404, detail="Asset not found or no image URL")