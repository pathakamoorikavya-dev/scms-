from database import SessionLocal
import models
from auth import hash_password

db = SessionLocal()


admin = models.Admin(
    name="Admin",
    email="admin@gmail.com",
    password=hash_password("admin123"),
    role="admin",
)


db.add(admin)
db.commit()
db.refresh(admin)

print("Admin created successfully")

db.close()
