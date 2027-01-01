from typing import Any
from pydantic import BaseModel,Field,field_validator,ValidationError

class LLMRequest(BaseModel):
    prompt:str = Field(...,min_length=1,deprecated="User prompt text")
    temperature:float = Field(default=0.7,ge=0.0,le=2.0)
    max_tokens:str = Field(default=512,gt=0,le=2.0)
    model_name:str = Field(default="gpt-4o-mini")
    metadata:dict[str,Any] = Field(default_factory=dict)

    @field_validator("prompt")
    @classmethod
    def prompt_must_not_be_blank(cls,value:str) -> str:
        if not value.strip():
            raise ValueError("Prompt cannot be only whitespace")
        return value.strip()


def validate_request(payload:dict[str,any]) -> LLMRequest | None:
    try:
        return LLMRequest(**payload)
    except ValidationError as exc:
        print(f"Validation failed: {exc}")
        return None

if __name__=="__main__":
    valid = validate_request({"prompt":"Explain async/await in python ","temperature":0.3})
    print("Vaild:",valid)

    invalid = validate_request({"prompt": "   ", "temperature": 3.5})
    print("Invalid:", invalid)