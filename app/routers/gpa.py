from app.schemas.gpa import CGPARequest, GPAResponse, SGPARequest
from app.services.calculator import compute_cgpa, compute_sgpa
from fastapi import APIRouter

router = APIRouter(prefix="/gpa", tags=["GPA Calculator"])


@router.post("/sgpa", response_model=GPAResponse)
def calculate_sgpa(payload: SGPARequest):
  return compute_sgpa(payload.courses)


@router.post("/cgpa", response_model=GPAResponse)
def calculate_cgpa(payload: CGPARequest):
  return compute_cgpa(
      prev_cgpa=payload.previous_cgpa,
      prev_credits=payload.previous_credits,
      current_courses=payload.current_courses,
  )