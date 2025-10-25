"""Integration tests for adding inventory items."""

import tempfile
from pathlib import Path

import pytest

from home_inventory.lib.errors import DuplicateItemError
from home_inventory.models.inventory_item import AddItemRequest
from home_inventory.services.inventory_service import InventoryService


class TestAddItemIntegration:
    """Integration tests for the add item functionality."""

    @pytest.fixture
    def temp_db(self):
        """Create a temporary database for testing."""
        with tempfile.TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "test.db"
            yield str(db_path)

    def test_add_item_success_integration(self, temp_db):
        """Test successful addition of an item through the service."""
        service = InventoryService(temp_db)

        request = AddItemRequest(
            name="Laptop",
            description="Dell XPS 13",
            quantity=1
        )

        item = service.add_item(request)

        assert item.name == "Laptop"
        assert item.description == "Dell XPS 13"
        assert item.quantity == 1
        assert item.id is not None
        assert item.created_at is not None
        assert item.updated_at is not None

    def test_add_item_minimal_integration(self, temp_db):
        """Test adding an item with minimal required fields."""
        service = InventoryService(temp_db)

        request = AddItemRequest(
            name="Hammer",
            quantity=2
        )

        item = service.add_item(request)

        assert item.name == "Hammer"
        assert item.description is None
        assert item.quantity == 2

    def test_add_duplicate_item_integration(self, temp_db):
        """Test that adding duplicate items raises an error."""
        service = InventoryService(temp_db)

        request = AddItemRequest(name="Laptop", quantity=1)

        # First add should succeed
        service.add_item(request)

        # Second add should fail
        with pytest.raises(DuplicateItemError, match="already exists"):
            service.add_item(request)

    def test_add_item_persistence_integration(self, temp_db):
        """Test that added items persist in the database."""
        service = InventoryService(temp_db)

        request = AddItemRequest(
            name="Monitor",
            description="27 inch 4K",
            quantity=1
        )

        item = service.add_item(request)

        # Create a new service instance to test persistence
        service2 = InventoryService(temp_db)
        retrieved = service2.get_item_by_name("Monitor")

        assert retrieved is not None
        assert retrieved.name == item.name
        assert retrieved.description == item.description
        assert retrieved.quantity == item.quantity
        assert retrieved.id == item.id

    def test_add_multiple_items_integration(self, temp_db):
        """Test adding multiple different items."""
        service = InventoryService(temp_db)

        items_data = [
            ("Laptop", "Dell XPS", 1),
            ("Mouse", "Wireless", 2),
            ("Keyboard", "Mechanical", 1)
        ]

        added_items = []
        for name, desc, qty in items_data:
            request = AddItemRequest(name=name, description=desc, quantity=qty)
            item = service.add_item(request)
            added_items.append(item)

        # Verify all items were added
        all_items = service.get_all_items()
        assert len(all_items) == 3

        # Verify each item exists
        for item in added_items:
            found = service.get_item_by_name(item.name)
            assert found is not None
            assert found.name == item.name

    def test_add_item_timestamps_integration(self, temp_db):
        """Test that timestamps are properly set on item creation."""
        service = InventoryService(temp_db)

        request = AddItemRequest(name="Tablet", quantity=1)
        item = service.add_item(request)

        assert item.created_at is not None
        assert item.updated_at is not None
        # For new items, created_at and updated_at should be the same
        assert item.created_at == item.updated_at
