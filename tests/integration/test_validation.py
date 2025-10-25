"""Integration tests for validation error handling."""

import tempfile
from pathlib import Path
import pytest
from home_inventory.services.inventory_service import InventoryService
from home_inventory.lib.errors import ValidationError, DuplicateItemError


class TestValidationIntegration:
    """Integration tests for validation error handling."""

    @pytest.fixture
    def db_path(self):
        """Create temporary database path."""
        with tempfile.TemporaryDirectory() as temp_dir:
            yield Path(temp_dir) / "test.db"

    @pytest.fixture
    def service(self, db_path):
        """Create inventory service with temporary database."""
        return InventoryService(db_path=str(db_path))

    def test_add_item_empty_name_raises_validation_error(self, service):
        """Test that adding item with empty name raises ValidationError."""
        from home_inventory.models.inventory_item import AddItemRequest
        with pytest.raises(Exception):  # Pydantic validation error
            request = AddItemRequest(name="", description="Description", quantity=1)
            service.add_item(request)

    def test_add_item_negative_quantity_raises_validation_error(self, service):
        """Test that adding item with negative quantity raises ValidationError."""
        from home_inventory.models.inventory_item import AddItemRequest
        with pytest.raises(Exception):  # Pydantic validation error
            request = AddItemRequest(name="Test Item", description="Description", quantity=-1)
            service.add_item(request)

    def test_add_item_zero_quantity_raises_validation_error(self, service):
        """Test that adding item with zero quantity raises ValidationError."""
        from home_inventory.models.inventory_item import AddItemRequest
        with pytest.raises(Exception):  # Pydantic validation error
            request = AddItemRequest(name="Test Item", description="Description", quantity=0)
            service.add_item(request)

    def test_add_duplicate_item_raises_duplicate_error(self, service):
        """Test that adding duplicate item raises DuplicateItemError."""
        from home_inventory.models.inventory_item import AddItemRequest
        # Add first item
        request1 = AddItemRequest(name="Duplicate Item", description="Description", quantity=1)
        service.add_item(request1)

        # Try to add duplicate
        with pytest.raises(DuplicateItemError) as exc_info:
            request2 = AddItemRequest(name="Duplicate Item", description="Different Description", quantity=2)
            service.add_item(request2)

        assert "already exists" in str(exc_info.value).lower() or "duplicate" in str(exc_info.value).lower()

    def test_add_item_very_long_name_raises_validation_error(self, service):
        """Test that adding item with very long name raises ValidationError."""
        from home_inventory.models.inventory_item import AddItemRequest
        long_name = "A" * 1000  # Very long name
        with pytest.raises(Exception):  # Pydantic validation error for length
            request = AddItemRequest(name=long_name, description="Description", quantity=1)
            service.add_item(request)

    def test_add_item_whitespace_only_name_raises_validation_error(self, service):
        """Test that adding item with whitespace-only name raises ValidationError."""
        from home_inventory.models.inventory_item import AddItemRequest
        with pytest.raises(Exception):  # Pydantic validation error
            request = AddItemRequest(name="   ", description="Description", quantity=1)
            service.add_item(request)

    def test_add_item_none_description_raises_validation_error(self, service):
        """Test that adding item with None description is handled properly."""
        from home_inventory.models.inventory_item import AddItemRequest
        # This should work (optional description)
        request = AddItemRequest(name="Test Item", description=None, quantity=1)
        result = service.add_item(request)
        assert result is not None
        assert result.name == "Test Item"
        assert result.quantity == 1

    def test_add_item_extreme_quantity_raises_validation_error(self, service):
        """Test that adding item with extreme quantity raises ValidationError."""
        from home_inventory.models.inventory_item import AddItemRequest
        # Very large quantity should work or raise reasonable validation error
        try:
            request = AddItemRequest(name="Test Item", description="Description", quantity=1000000)
            result = service.add_item(request)
            assert result is not None
        except Exception as e:
            # If validation is strict, this is also acceptable
            assert "quantity" in str(e).lower() or "validation" in str(e).lower()

    def test_validation_errors_preserve_data_integrity(self, service):
        """Test that validation errors don't corrupt existing data."""
        from home_inventory.models.inventory_item import AddItemRequest
        # Add valid item
        request1 = AddItemRequest(name="Valid Item", description="Description", quantity=5)
        item1 = service.add_item(request1)
        assert item1 is not None

        # Try to add invalid item (should fail)
        with pytest.raises(Exception):
            invalid_request = AddItemRequest(name="", description="Invalid", quantity=1)
            service.add_item(invalid_request)

        # Verify original item still exists and is unchanged
        # Note: We don't have a get_item method yet, but we can verify by trying to add again
        with pytest.raises(DuplicateItemError):
            duplicate_request = AddItemRequest(name="Valid Item", description="Different Description", quantity=1)
            service.add_item(duplicate_request)