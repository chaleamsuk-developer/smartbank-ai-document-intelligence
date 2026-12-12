from pydantic import BaseModel, Field
from typing import Optional

class BankingExtraction(BaseModel):
    document_type: str = "unknown"
    customer_name: Optional[str] = None
    document_number: Optional[str] = None
    document_date: Optional[str] = None
    amount: Optional[str] = None
    currency: Optional[str] = None
    key_information: list[str] = Field(default_factory=list)
    missing_information: list[str] = Field(default_factory=list)
    note: str = "Verify extracted fields against the original document."
