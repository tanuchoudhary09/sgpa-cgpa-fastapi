from app.routers import gpa
from fastapi import FastAPI

app = FastAPI(
    title="SGPA & CGPA Calculator API",
    description="Modular FastAPI service for calculating SGPA and CGPA",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(gpa.router)


@app.get("/", tags=["Health"])
def root():
  return {"message": "SGPA & CGPA Calculator API is running!"}