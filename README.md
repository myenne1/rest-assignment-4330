# REST Assignment 4330

## Setup

```bash
# Clone and navigate
git clone <repository-url>
cd REST-Assignment-4330

# Create virtual environment (Linux)
python3 -m venv .venv

# Activate virtual environment (Linux)
source .venv/bin/activate

# Upgrade pip
python3 -m pip install --upgrade pip

# Install dependencies
pip3 install -r requirements.txt

# Run the application with host binding for remote access
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

---

## Testing with Postman

### 1. Check if server is running
- **Method:** `GET`  
- **URL:** `http://localhost:8000/api`  
- **Send request** → should return a JSON list of all assets.

---

### 2. Get all assets
- **Method:** `GET`  
- **URL:** `http://localhost:8000/api`  
- **Response:** Pretty JSON view of all assets.

---

### 3. Get a single asset
- **Method:** `GET`  
- **URL:** `http://localhost:8000/api/200`  
- Replace `200` with the code of the asset you want.  
- **Response:** Single asset object.

---

### 4. Create a new asset
- **Method:** `POST`  
- **URL:** `http://localhost:8000/api`  
- **Body → raw → JSON**  
```json
{
  "code": 418,
  "name": "I am a teapot",
  "message": "The server refuses the attempt to brew coffee with a teapot.",
  "image_url": "https://example.com/teapot.jpg"
}
```
- **Response:** Newly created asset.

---

### 5. Update an asset
- **Method:** `PUT`  
- **URL:** `http://localhost:8000/api/200`  
- **Body → raw → JSON**  
```json
{
  "code": 200,
  "name": "OK",
  "message": "Updated message!",
  "image_url": "https://example.com/ok.jpg"
}
```
- **Response:** Updated asset object.

---

### 6. Delete an asset
- **Method:** `DELETE`  
- **URL:** `http://localhost:8000/api/200`  
- **Response:** Confirmation of deleted asset.

---

### 7. View asset image in browser
- **Method:** `GET`  
- **URL:** `http://localhost:8000/api/200/image`  
- **Response:** An HTML page displaying the asset name, message, and embedded image.
