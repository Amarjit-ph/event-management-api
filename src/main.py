from fastapi import FastAPI
from . import models
from .database import engine
from .routers import event_routes
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
origins = [
    "http://localhost:3000",   # Next.js dev server
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

models.Base.metadata.create_all(bind=engine)

app.include_router(event_routes.router, prefix="/api/v1", tags=["Event"])
