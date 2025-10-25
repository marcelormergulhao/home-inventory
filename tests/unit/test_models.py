"""Unit tests for inventory item models."""


import pytest

from home_inventory.models.inventory_item import (
    AddItemRequest,
    InventoryItem,
    UpdateItemRequest,
)


class TestInventoryItem:
    """Test InventoryItem model."""

    def test_valid_item_creation(self):
        """Test creating a valid inventory item."""
        item = InventoryItem(
            name="Laptop",
            description="Dell XPS 13",
            quantity=1
        )
        assert item.name == "Laptop"
        assert item.description == "Dell XPS 13"
        assert item.quantity == 1
        assert item.id is None
        assert item.created_at is None
        assert item.updated_at is None

    def test_item_with_optional_fields(self):
        """Test creating an item without description."""
        item = InventoryItem(
            name="Hammer",
            quantity=1
        )
        assert item.name == "Hammer"
        assert item.description is None
        assert item.quantity == 1

    def test_empty_name_validation(self):
        """Test that empty name raises validation error."""
        with pytest.raises(Exception):  # Pydantic raises ValidationError
            InventoryItem(name="", quantity=1)

    def test_whitespace_name_validation(self):
        """Test that whitespace-only name raises validation error."""
        with pytest.raises(ValueError, match="name cannot be empty"):
            InventoryItem(name="   ", quantity=1)

    def test_name_stripping(self):
        """Test that name is stripped of whitespace."""
        item = InventoryItem(name="  Laptop  ", quantity=1)
        assert item.name == "Laptop"

    def test_zero_quantity_validation(self):
        """Test that zero quantity raises validation error."""
        with pytest.raises(ValueError):
            InventoryItem(name="Laptop", quantity=0)

    def test_negative_quantity_validation(self):
        """Test that negative quantity raises validation error."""
        with pytest.raises(ValueError):
            InventoryItem(name="Laptop", quantity=-1)

    def test_description_stripping(self):
        """Test that description is stripped and empty descriptions become None."""
        item = InventoryItem(name="Laptop", description="  ", quantity=1)
        assert item.description is None

    def test_description_preservation(self):
        """Test that non-empty descriptions are preserved."""
        item = InventoryItem(name="Laptop", description="Dell XPS", quantity=1)
        assert item.description == "Dell XPS"


class TestAddItemRequest:
    """Test AddItemRequest model."""

    def test_valid_request_creation(self):
        """Test creating a valid add item request."""
        request = AddItemRequest(
            name="Laptop",
            description="Dell XPS 13",
            quantity=1
        )
        assert request.name == "Laptop"
        assert request.description == "Dell XPS 13"
        assert request.quantity == 1

    def test_request_without_description(self):
        """Test creating request without description."""
        request = AddItemRequest(
            name="Hammer",
            quantity=1
        )
        assert request.name == "Hammer"
        assert request.description is None
        assert request.quantity == 1

    def test_empty_name_validation_request(self):
        """Test that empty name in request raises validation error."""
        with pytest.raises(Exception):  # Pydantic raises ValidationError
            AddItemRequest(name="", quantity=1)

    def test_whitespace_name_validation_request(self):
        """Test that whitespace-only name in request raises validation error."""
        with pytest.raises(ValueError, match="name cannot be empty"):
            AddItemRequest(name="   ", quantity=1)

    def test_zero_quantity_validation_request(self):
        """Test that zero quantity in request raises validation error."""
        with pytest.raises(ValueError):
            AddItemRequest(name="Laptop", quantity=0)


class TestUpdateItemRequest:
    """Test UpdateItemRequest model."""

    def test_valid_update_request(self):
        """Test creating a valid update request."""
        request = UpdateItemRequest(
            name="Laptop",
            description="Updated description",
            quantity=5
        )
        assert request.name == "Laptop"
        assert request.description == "Updated description"
        assert request.quantity == 5

    def test_partial_update_request(self):
        """Test creating partial update request."""
        request = UpdateItemRequest(name="Hammer", description="New description")
        assert request.name == "Hammer"
        assert request.description == "New description"
        assert request.quantity is None

    def test_empty_update_request(self):
        """Test creating minimal update request."""
        request = UpdateItemRequest(name="Screwdriver")
        assert request.name == "Screwdriver"
        assert request.description is None
        assert request.quantity is None

    def test_zero_quantity_validation_update(self):
        """Test that zero quantity in update raises validation error."""
        with pytest.raises(ValueError):
            UpdateItemRequest(quantity=0)

    def test_description_stripping_update(self):
        """Test that empty description in update becomes None."""
        request = UpdateItemRequest(name="Hammer", description="  ")
        assert request.description is None
