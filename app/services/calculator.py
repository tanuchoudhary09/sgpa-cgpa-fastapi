from app.schemas.gpa import CourseInput


def get_verdict(gpa: float) -> str:
  if gpa >= 9.0:
    return "Outstanding"
  if gpa >= 8.0:
    return "First Class with Distinction"
  if gpa >= 6.5:
    return "First Class"
  if gpa >= 5.0:
    return "Pass"
  return "Needs Improvement"


def compute_sgpa(courses: list[CourseInput]) -> dict:
  total_credits = sum(course.credits for course in courses)
  weighted_sum = sum(course.credits * course.grade for course in courses)
  sgpa = round(weighted_sum / total_credits, 2)
  return {
      "total_credits": total_credits,
      "gpa": sgpa,
      "verdict": get_verdict(sgpa),
  }


def compute_cgpa(
    prev_cgpa: float, prev_credits: int, current_courses: list[CourseInput]
) -> dict:
  current_result = compute_sgpa(current_courses)
  current_credits = current_result["total_credits"]
  current_sgpa = current_result["gpa"]

  combined_credits = prev_credits + current_credits
  combined_points = (prev_cgpa * prev_credits) + (
      current_sgpa * current_credits
  )
  updated_cgpa = round(combined_points / combined_credits, 2)

  return {
      "total_credits": combined_credits,
      "gpa": updated_cgpa,
      "verdict": get_verdict(updated_cgpa),
  }