from pydantic import BaseModel, Field, field_validator

GRADE_MAP = {
    "S": 10.0,
    "O": 10.0,
    "A+": 9.5,
    "A": 9.0,
    "B+": 8.5,
    "B": 8.0,
    "C": 7.0,
    "D": 6.0,
    "P": 5.0,
    "F": 0.0,
}


class CourseInput(BaseModel):
  name: str = Field(..., min_length=1, examples=["Signals and Systems"])
  credits: int = Field(..., gt=0, le=10, examples=[4])
  grade: str | float = Field(..., examples=["A"])

  @field_validator("grade")
  @classmethod
  def parse_grade(cls, value: str | float) -> float:
    if isinstance(value, str):
      cleaned = value.strip().upper()
      if cleaned not in GRADE_MAP:
        raise ValueError(
            f"Invalid grade '{value}'. Use 0-10 or {list(GRADE_MAP.keys())}"
        )
      return GRADE_MAP[cleaned]
    if not (0.0 <= value <= 10.0):
      raise ValueError("Numeric grade point must be between 0 and 10")
    return float(value)


class SGPARequest(BaseModel):
  courses: list[CourseInput] = Field(..., min_length=1)


class CGPARequest(BaseModel):
  previous_cgpa: float = Field(..., ge=0.0, le=10.0, examples=[7.83])
  previous_credits: int = Field(..., gt=0, examples=[36])
  current_courses: list[CourseInput] = Field(..., min_length=1)


class GPAResponse(BaseModel):
  total_credits: int
  gpa: float
  verdict: str