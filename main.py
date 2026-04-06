from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
import google.generativeai as genai
import json
import os
from dotenv import load_dotenv

# 1. Load the hidden environment variables from your .env file
load_dotenv()

# 2. Initialize the API
app = FastAPI(title="AI JSON Formatter API (Full Stack Edition)")

# 3. Securely fetch the API key
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("API Key not found. Please check your .env file.")

genai.configure(api_key=api_key)

# 4. Initialize the Gemini model
# We use 2.5 Flash and force it to output strict JSON
model = genai.GenerativeModel(
    'models/gemini-2.5-flash',
    generation_config={"response_mime_type": "application/json"}
)

# 5. Define what data the API expects to receive
class ExtractRequest(BaseModel):
    messy_text: str
    target_fields: list[str]

# 6. ROUTE 1: The Frontend (User Interface)
@app.get("/")
async def serve_frontend():
    # This looks for index.html in the same folder and sends it to the browser
    return FileResponse("index.html")

# 7. ROUTE 2: The Backend (AI Logic)
@app.post("/extract-json")
async def extract_data(request: ExtractRequest):
    try:
        # The System Prompt
        prompt = f"""
        You are a highly precise data extraction API. 
        Extract the following fields from the source text: {request.target_fields}.
        
        Source text:
        {request.messy_text}
        """

        # Call the AI and parse the JSON string into a real dictionary
        response = model.generate_content(prompt)
        extracted_data = json.loads(response.text)
        
        return {"status": "success", "data": extracted_data}

    except Exception as e:
        # Catch any errors and send them back cleanly
        raise HTTPException(status_code=500, detail=str(e))