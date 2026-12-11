"""Common models for the application."""

from pydantic import BaseModel, Field


class Debtor(BaseModel):
    """A debtor with a name and ID."""
    
    name: str=Field(alias="firstname")
    chat_id: str