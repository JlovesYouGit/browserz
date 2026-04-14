from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
from browser.main import AdvancedBrowser
import threading
import time

app = FastAPI(title="Advanced Browser API")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global browser instance
browser = None
browser_lock = threading.Lock()

class SearchQuery(BaseModel):
    query: str

class URLRequest(BaseModel):
    url: str

@app.on_event("startup")
async def startup_event():
    """Initialize the browser when the API starts"""
    global browser
    with browser_lock:
        if browser is None:
            browser = AdvancedBrowser()
            browser.start()

@app.on_event("shutdown")
async def shutdown_event():
    """Clean up when the API shuts down"""
    global browser
    with browser_lock:
        if browser:
            browser.stop()

@app.get("/")
async def root():
    return {"message": "Advanced Information Aggregation Browser API"}

@app.post("/search")
async def search(query: SearchQuery):
    """Perform intelligent research on a topic"""
    global browser
    with browser_lock:
        if not browser:
            raise HTTPException(status_code=503, detail="Browser not initialized")
        
        try:
            result = browser.search_and_research(query.query)
            return result
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

@app.post("/browse")
async def browse(request: URLRequest):
    """Browse a URL with verification"""
    global browser
    with browser_lock:
        if not browser:
            raise HTTPException(status_code=503, detail="Browser not initialized")
        
        try:
            result = browser.browse_with_verification(request.url)
            return result
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    """Check if the browser is running"""
    global browser
    with browser_lock:
        if browser:
            return {"status": "running"}
        else:
            return {"status": "not initialized"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)