from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, field_validator
import re

app = FastAPI()

students_db = [
    {
        "full_name": "Existing Student",
        "email": "existing@gmail.com",
        "age": 22,
        "course": "java",
        "phone": "0912345678",
    }
]

EMAIL_REGEX = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"


class Student(BaseModel):
    full_name: str
    email: str
    age: int
    course: str
    phone: str

    @field_validator("full_name")
    @classmethod
    def validate_full_name(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError("Họ tên không được để trống")
        if len(v.strip()) < 3:
            raise ValueError("Họ tên phải có ít nhất 3 ký tự")
        return v.strip()

    @field_validator("email")
    @classmethod
    def validate_email(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError("Email không được để trống")
        if not re.match(EMAIL_REGEX, v.strip()):
            raise ValueError("Email sai định dạng")
        return v.strip().lower()


@app.post("/students")
def create_student(student: Student):
    for s in students_db:
        if s["email"] == student.email:
            raise HTTPException(status_code=400, detail="Email đã tồn tại trong hệ thống")

    new_student = student.model_dump()
    students_db.append(new_student)

    return {
        "message": "Thêm học viên thành công",
        "data": new_student,
    }