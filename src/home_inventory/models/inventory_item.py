"""Data models for inventory items."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, field_validator


class InventoryItem(BaseModel):
    """Represents an inventory item with validation rules."""

    id: Optional[int] = Field(default=None, description="Auto-generated unique identifier")
    name: str = Field(..., min_length=1, description="Unique item name")
    description: Optional[str] = Field(default=None, description="Optional item description")
    quantity: int = Field(..., gt=0, description="Item quantity (must be positive)")
    created_at: Optional[datetime] = Field(default=None, description="Creation timestamp")
    updated_at: Optional[datetime] = Field(default=None, description="Last update timestamp")

    @field_validator('name')
    @classmethod
    def validate_name(cls, v: str) -> str:
        """Validate item name is not empty or whitespace-only."""
        if not v or not v.strip():
            raise ValueError("name cannot be empty or whitespace-only")
        if len(v.strip()) > 255:
            raise ValueError("name cannot be longer than 255 characters")
        return v.strip()

    @field_validator('description')
    @classmethod
    def validate_description(cls, v: Optional[str]) -> Optional[str]:
        """Validate description (optional field)."""
        if v is not None:
            return v.strip() or None
        return v

    class Config:
        """Pydantic configuration."""
        from_attributes = True  # Allow creation from SQLAlchemy/ORM objects


class AddItemRequest(BaseModel):
    """Request model for adding new inventory items."""

    name: str = Field(..., min_length=1, max_length=255, description="Item name")
    description: Optional[str] = Field(default=None, max_length=1000, description="Optional item description")
    quantity: int = Field(..., gt=0, le=999999, description="Item quantity (1-999999)")

    @field_validator('name')
    @classmethod
    def validate_name(cls, v: str) -> str:
        """Validate item name."""
        if not v or not v.strip():
            raise ValueError("name cannot be empty or whitespace-only")
        if len(v.strip()) > 255:
            raise ValueError("name cannot be longer than 255 characters")
        return v.strip()

    @field_validator('description')
    @classmethod
    def validate_description(cls, v: Optional[str]) -> Optional[str]:
        """Validate description."""
        if v is not None:
            stripped = v.strip()
            if len(stripped) > 1000:
                raise ValueError("description cannot be longer than 1000 characters")
            return stripped or None
        return v


class UpdateItemRequest(BaseModel):
    """Request model for updating existing inventory items."""

    name: str = Field(..., min_length=1, max_length=255, description="Item name to update")
    description: Optional[str] = Field(default=None, max_length=1000, description="Updated item description")
    quantity: Optional[int] = Field(default=None, gt=0, le=999999, description="Updated item quantity")

    @field_validator('name')
    @classmethod
    def validate_name(cls, v: str) -> str:
        """Validate item name."""
        if not v or not v.strip():
            raise ValueError("name cannot be empty or whitespace-only")
        if len(v.strip()) > 255:
            raise ValueError("name cannot be longer than 255 characters")
        return v.strip()

    @field_validator('description')
    @classmethod
    def validate_description(cls, v: Optional[str]) -> Optional[str]:
        """Validate description."""
        if v is not None:
            stripped = v.strip()
            if len(stripped) > 1000:
                raise ValueError("description cannot be longer than 1000 characters")
            return stripped or None
        return v
