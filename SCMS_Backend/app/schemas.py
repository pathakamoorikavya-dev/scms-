from pydantic import BaseModel, EmailStr

# ================= USER SCHEMAS =================


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: str

    class Config:
        from_attributes = True


# ================= STUDENT SCHEMAS =================


class StudentCreate(BaseModel):
    full_name: str
    usn: str
    email: EmailStr
    department: str
    year: int


class StudentResponse(BaseModel):
    id: int
    full_name: str
    usn: str
    email: EmailStr
    department: str
    year: int

    class Config:
        from_attributes = True

        # ORGANIZATION SCHEMAS


class OrganizationCreate(BaseModel):
    name: str
    email: EmailStr
    phone: str
    address: str
    website: str | None = None


class OrganizationResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: str
    address: str
    website: str | None = None

    class Config:
        from_attributes = True


# VERIFICATION SCHEMAS


class VerificationCreate(BaseModel):
    student_id: int | None = None
    organization_id: int | None = None
    status: str = "pending"
    remarks: str | None = None


class VerificationResponse(BaseModel):
    id: int
    student_id: int | None
    organization_id: int | None
    status: str
    remarks: str | None

    class Config:
        from_attributes = True

        # ADMIN SCHEMAS


class AdminCreate(BaseModel):
    name: str
    email: EmailStr
    password: str


class AdminLogin(BaseModel):
    email: EmailStr
    password: str


class AdminResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: str

    class Config:
        from_attributes = True
