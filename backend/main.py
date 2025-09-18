from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.routes.complaint import router as complaint_router
from backend.database import init_db

# ✅ Create FastAPI app
app = FastAPI()

# ✅ Setup CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Root endpoint
@app.get("/")
def root():
    return {"message": "Backend is running!"}

# ✅ Register complaint routes
app.include_router(complaint_router)

# ✅ Initialize DB on startup
@app.on_event("startup")
def on_startup():
    init_db()
