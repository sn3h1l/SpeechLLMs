from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Phone Number Validator API")

# Request model
class PhoneNumberRequest(BaseModel):
    phone_number: str

# Response model
class ValidationResponse(BaseModel):
    valid: bool
    message: str
    phone_number: str

@app.post("/validate", response_model=ValidationResponse)
async def validate_phone_number(request: PhoneNumberRequest):
    """
    Validates if a phone number is exactly 10 digits long and contains only numeric characters.
    """
    phone = request.phone_number.strip()
    
    # Check if length is 10 and all characters are digits
    is_valid = len(phone) == 10 and phone.isdigit()
    
    if is_valid:
        message = f"Phone number {phone} is valid"
    else:
        reasons = []
        if len(phone) != 10:
            reasons.append(f"length is {len(phone)} instead of 10")
        if not phone.isdigit():
            reasons.append("contains non-numeric characters")
        
        message = f"Phone number is invalid: {', '.join(reasons)}"
    
    return ValidationResponse(
        valid=is_valid,
        message=message,
        phone_number=phone
    )

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"status": "active", "service": "Phone Number Validator"}

# To run locally:
# uvicorn main:app --reload --host 0.0.0.0 --port 8000