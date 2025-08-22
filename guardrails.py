
from pydantic import BaseModel, ValidationError
from typing import Optional
import re
from context import UserSessionContext
class ValidationResult(BaseModel):
    is_valid: bool
    message: Optional[str] = None

def validate_input(input_text: str, context: UserSessionContext) -> ValidationResult:
    return ValidationResult(is_valid=True)

def validate_output(output: dict, context: UserSessionContext) -> dict:
    try:
        if not isinstance(output, dict):
            return {"error": "Output must be a dictionary"}
        return output
    except ValidationError as e:
        return {"error": f"Output validation failed: {str(e)}"}

validate_goal_input = validate_input
