"""Input validation and sanitization utilities."""
from typing import Any, Optional
import re
from email_validator import validate_email as ev_validate_email
from email_validator import EmailNotValidError

def validate_input(value: Any, field_type: str = "string", min_length: int = 0, max_length: int = 1000) -> tuple[bool, Optional[str]]:
    if value is None:
        return False, "Value cannot be None"
    if field_type == "string":
        if not isinstance(value, str):
            return False, "Value must be a string"
        if len(value) < min_length:
            return False, f"Value must be at least {min_length} characters"
        if len(value) > max_length:
            return False, f"Value must not exceed {max_length} characters"
        return True, None
    return False, f"Unknown field type: {field_type}"

def validate_email(email: str) -> tuple[bool, Optional[str]]:
    try:
        ev_validate_email(email)
        return True, None
    except EmailNotValidError as e:
        return False, str(e)