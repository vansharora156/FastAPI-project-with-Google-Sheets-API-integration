from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from sheets_service import SheetsService
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="FastAPI Google Sheets Integration")

# Configuration
CREDENTIALS_FILE = os.getenv("GOOGLE_CREDENTIALS_FILE", "credentials.json")
SPREADSHEET_ID = os.getenv("SPREADSHEET_ID")

# Initialize Sheets Service
# In a real app, you might want to use dependency injection
try:
    sheets = SheetsService(CREDENTIALS_FILE)
except Exception as e:
    print(f"Warning: Sheets Service not initialized: {e}")
    sheets = None

class SheetData(BaseModel):
    range: str

class AppendData(BaseModel):
    range: str
    values: List[str | int | float]

class UpdateData(BaseModel):
    range: str
    values: List[List[str | int | float]]

@app.get("/", tags=["General"])
async def root():
    return {
        "message": "Welcome to FastAPI Google Sheets API",
        "docs": "/docs",
        "status": "Service Ready" if sheets else "Credentials Missing"
    }

@app.get("/metadata", tags=["Sheets"])
async def get_metadata(spreadsheet_id: Optional[str] = None):
    if not sheets:
        raise HTTPException(status_code=500, detail="Sheets Service not initialized")
    
    sid = spreadsheet_id or SPREADSHEET_ID
    if not sid or sid == "your_spreadsheet_id_here":
        raise HTTPException(status_code=400, detail="Valid Spreadsheet ID not provided in .env or params")
        
    metadata = sheets.get_spreadsheet_metadata(sid)
    if metadata is None:
        raise HTTPException(status_code=404, detail="Could not fetch metadata")
    return metadata

@app.get("/read/{range_name}", tags=["Data Operations"])
async def read_sheet(range_name: str, spreadsheet_id: Optional[str] = None):
    if not sheets:
        raise HTTPException(status_code=500, detail="Sheets Service not initialized")
    
    sid = spreadsheet_id or SPREADSHEET_ID
    if not sid or sid == "your_spreadsheet_id_here":
        raise HTTPException(status_code=400, detail="Valid Spreadsheet ID not provided")
        
    data = sheets.read_range(sid, range_name)
    if data is None:
        raise HTTPException(status_code=404, detail="Data not found or error occurred")
    return {"range": range_name, "values": data}

@app.post("/append", tags=["Data Operations"])
async def append_to_sheet(data: AppendData, spreadsheet_id: Optional[str] = None):
    if not sheets:
        raise HTTPException(status_code=500, detail="Sheets Service not initialized")
        
    sid = spreadsheet_id or SPREADSHEET_ID
    if not sid or sid == "your_spreadsheet_id_here":
        raise HTTPException(status_code=400, detail="Valid Spreadsheet ID not provided")
        
    result = sheets.append_row(sid, data.range, data.values)
    if result is None:
        raise HTTPException(status_code=500, detail="Failed to append data")
    return {"message": "Data appended successfully", "result": result}

@app.put("/update", tags=["Data Operations"])
async def update_sheet(data: UpdateData, spreadsheet_id: Optional[str] = None):
    if not sheets:
        raise HTTPException(status_code=500, detail="Sheets Service not initialized")
        
    sid = spreadsheet_id or SPREADSHEET_ID
    if not sid or sid == "your_spreadsheet_id_here":
        raise HTTPException(status_code=400, detail="Valid Spreadsheet ID not provided")
        
    result = sheets.update_range(sid, data.range, data.values)
    if result is None:
        raise HTTPException(status_code=500, detail="Failed to update data")
    return {"message": "Data updated successfully", "result": result}

@app.delete("/clear/{range_name}", tags=["Data Operations"])
async def clear_sheet(range_name: str, spreadsheet_id: Optional[str] = None):
    if not sheets:
        raise HTTPException(status_code=500, detail="Sheets Service not initialized")
        
    sid = spreadsheet_id or SPREADSHEET_ID
    if not sid or sid == "your_spreadsheet_id_here":
        raise HTTPException(status_code=400, detail="Valid Spreadsheet ID not provided")
        
    result = sheets.clear_range(sid, range_name)
    if result is None:
        raise HTTPException(status_code=500, detail="Failed to clear range")
    return {"message": "Range cleared successfully", "result": result}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
