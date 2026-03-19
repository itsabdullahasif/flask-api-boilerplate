# flask-api-boilerplate/app/api/schemas.py

# Using Pydantic for simple, robust data validation.
# If Pydantic is not installed, a simple manual validation can be used.

try:
    from pydantic import BaseModel, Field, ValidationError
except ImportError:
    class BaseModel: # Dummy base class if Pydantic isn't there
        @classmethod
        def validate(cls, data):
            return data # Passthrough

    class Field: # Dummy Field for structure
        def __init__(self, *args, **kwargs):
            pass
    print("Warning: Pydantic not found. Using basic passthrough validation.")


class DataItemSchema(BaseModel):
    name: str = Field(..., description="Name of the item.")
    value: int = Field(..., ge=0, description="Numerical value, must be non-negative.")
    description: str | None = Field(None, description="Optional description.")

class UpdateItemSchema(BaseModel):
    name: str | None = Field(None, description="Optional new name of the item.")
    value: int | None = Field(None, ge=0, description="Optional new numerical value, must be non-negative.")
    description: str | None = Field(None, description="Optional new description.")

# Example of how validation would be used in a route:
# from flask import request
# try:
#    data = DataItemSchema.validate(request.json)
# except ValidationError as e:
#    return jsonify(e.errors()), 400
