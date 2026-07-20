from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from database import engine, Base
import models

from routers import users
from routers import student_routes
from routers import organization_routes
from routers import verification_routes
from routers import qr_routes
from routers import pdf_routes
from routers import auth_routes

app = FastAPI(title="SCMS Backend")


# CORS - allow frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"http://(localhost|127\.0\.0\.1):\d+",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Create database tables
Base.metadata.create_all(bind=engine)


# APIs
app.include_router(users.router)
app.include_router(student_routes.router)
app.include_router(organization_routes.router)
app.include_router(verification_routes.router)
app.include_router(qr_routes.router)
app.include_router(pdf_routes.router)
app.include_router(auth_routes.router)
app.mount("/qr_codes", StaticFiles(directory="qr_codes"), name="qr_codes")


@app.get("/")
def home():
    return {"message": "SCMS Backend Running"}
