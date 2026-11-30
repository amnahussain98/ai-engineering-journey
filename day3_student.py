from typing import Literal
from pydantic import BaseModel, Field, ValidationError


class Student(BaseModel):
    name: str                            # must be text
    roll_no: int 
    section: Literal["A", "B", "C"]                        # must be a whole number
    marks: float = Field(ge=0, le=100)   # must be between 0 and 100


s1 = Student(name="Ali",section="A", roll_no=101, marks=87.5)
print("Valid:", s1)

s2 = Student(name="Sara", section="A", roll_no="102", marks="91")
print("Converted:", s2)

try:
    Student(name="Bilal",section="B", roll_no="abc", marks=150)
except ValidationError as e:
    print("Rejected:")
    print(e)