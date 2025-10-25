"""Business logic service for inventory management."""

import sqlite3
from typing import List, Optional

from home_inventory.lib.database import ensure_database_exists, get_db_connection
from home_inventory.lib.errors import (
    DuplicateItemError,
    ItemNotFoundError,
    StorageError,
    ValidationError,
    get_logger,
    log_error,
    log_operation,
)
from home_inventory.models.inventory_item import (
    AddItemRequest,
    InventoryItem,
    UpdateItemRequest,
)


class InventoryService:
    """Service class for inventory operations."""

    def __init__(self, db_path: str = "inventory.db"):
        """Initialize the inventory service.

        Args:
            db_path: Path to the SQLite database file
        """
        self.db_path = db_path
        self.logger = get_logger(__name__)
        ensure_database_exists(db_path)

    def add_item(self, request: AddItemRequest) -> InventoryItem:
        """Add a new inventory item.

        Args:
            request: Add item request with item details

        Returns:
            The created inventory item

        Raises:
            ValidationError: If the request data is invalid
            DuplicateItemError: If an item with the same name already exists
            StorageError: If there's a database error
        """
        # Validate request data - Pydantic handles most validation, but we add business rules
        try:
            with get_db_connection(self.db_path) as conn:
                # Additional validation: check quantity is reasonable
                if request.quantity > 999999:
                    log_error(self.logger, ValidationError("Quantity too large"), {"operation": "add_item_validation", "quantity": request.quantity})
                    raise ValidationError("Quantity cannot exceed 999,999 items")

                # Early duplicate check (before hitting DB constraint)
                cursor = conn.execute(
                    "SELECT COUNT(*) FROM inventory_items WHERE name = ?",
                    (request.name,)
                )
                if cursor.fetchone()[0] > 0:
                    log_error(self.logger, DuplicateItemError(f"Duplicate item name: {request.name}"), {"operation": "add_item", "name": request.name})
                    raise DuplicateItemError(f"Item '{request.name}' already exists")

                # Log validation success
                log_operation(self.logger, "add_item_validation", {"name": request.name, "quantity": request.quantity})

                # Insert new item
                cursor = conn.execute(
                    """
                    INSERT INTO inventory_items (name, description, quantity)
                    VALUES (?, ?, ?)
                    """,
                    (request.name, request.description, request.quantity)
                )
                conn.commit()

                # Get the created item
                item_id = cursor.lastrowid
                cursor = conn.execute(
                    "SELECT id, name, description, quantity, created_at, updated_at FROM inventory_items WHERE id = ?",
                    (item_id,)
                )
                row = cursor.fetchone()

                if row:
                    item = InventoryItem(
                        id=row['id'],
                        name=row['name'],
                        description=row['description'],
                        quantity=row['quantity'],
                        created_at=row['created_at'],
                        updated_at=row['updated_at']
                    )
                    log_operation(self.logger, "add_item", {"item_id": item.id, "name": item.name})
                    return item
                else:
                    raise StorageError("Failed to retrieve created item")

        except sqlite3.IntegrityError as e:
            if "UNIQUE constraint failed" in str(e):
                raise DuplicateItemError(f"Item '{request.name}' already exists") from e
            else:
                log_error(self.logger, e, {"operation": "add_item", "name": request.name})
                raise StorageError(f"Database integrity error: {e}") from e
        except sqlite3.Error as e:
            log_error(self.logger, e, {"operation": "add_item", "name": request.name})
            raise StorageError(f"Database error: {e}") from e

    def get_item_by_name(self, name: str) -> Optional[InventoryItem]:
        """Get an inventory item by name.

        Args:
            name: Name of the item to retrieve

        Returns:
            The inventory item if found, None otherwise

        Raises:
            StorageError: If there's a database error
        """
        try:
            with get_db_connection(self.db_path) as conn:
                cursor = conn.execute(
                    "SELECT id, name, description, quantity, created_at, updated_at FROM inventory_items WHERE name = ?",
                    (name,)
                )
                row = cursor.fetchone()

                if row:
                    return InventoryItem(
                        id=row['id'],
                        name=row['name'],
                        description=row['description'],
                        quantity=row['quantity'],
                        created_at=row['created_at'],
                        updated_at=row['updated_at']
                    )
                return None

        except sqlite3.Error as e:
            log_error(self.logger, e, {"operation": "get_item_by_name", "name": name})
            raise StorageError(f"Database error: {e}") from e

    def get_all_items(self) -> List[InventoryItem]:
        """Get all inventory items.

        Returns:
            List of all inventory items

        Raises:
            StorageError: If there's a database error
        """
        try:
            with get_db_connection(self.db_path) as conn:
                cursor = conn.execute(
                    "SELECT id, name, description, quantity, created_at, updated_at FROM inventory_items ORDER BY name"
                )
                rows = cursor.fetchall()

                items = []
                for row in rows:
                    items.append(InventoryItem(
                        id=row['id'],
                        name=row['name'],
                        description=row['description'],
                        quantity=row['quantity'],
                        created_at=row['created_at'],
                        updated_at=row['updated_at']
                    ))
                return items

        except sqlite3.Error as e:
            log_error(self.logger, e, {"operation": "get_all_items"})
            raise StorageError(f"Database error: {e}") from e

    def update_item(self, request: UpdateItemRequest) -> InventoryItem:
        """Update an existing inventory item.

        Args:
            request: Update request with item name and new values

        Returns:
            The updated inventory item

        Raises:
            ItemNotFoundError: If the item doesn't exist
            StorageError: If there's a database error
        """
        try:
            with get_db_connection(self.db_path) as conn:
                # Check if item exists
                cursor = conn.execute(
                    "SELECT id FROM inventory_items WHERE name = ?",
                    (request.name,)
                )
                if not cursor.fetchone():
                    log_error(self.logger, ItemNotFoundError(f"Item '{request.name}' not found"), {"operation": "update_item", "name": request.name})
                    raise ItemNotFoundError(f"Item '{request.name}' not found")

                # Build update query dynamically
                update_fields = []
                values = []

                if request.description is not None:
                    update_fields.append("description = ?")
                    values.append(request.description)

                if request.quantity is not None:
                    update_fields.append("quantity = ?")
                    values.append(request.quantity)

                if update_fields:
                    update_fields.append("updated_at = CURRENT_TIMESTAMP")
                    values.append(request.name)

                    query = f"""
                    UPDATE inventory_items
                    SET {', '.join(update_fields)}
                    WHERE name = ?
                    """

                    # Add a small delay to ensure timestamp difference (SQLite CURRENT_TIMESTAMP precision)
                    import time
                    time.sleep(0.001)

                    conn.execute(query, values)
                    conn.commit()

                    # Return updated item
                    updated_item = self.get_item_by_name(request.name)
                    if updated_item:
                        log_operation(self.logger, "update_item", {"item_id": updated_item.id, "name": updated_item.name})
                        return updated_item
                    else:
                        raise StorageError("Failed to retrieve updated item")
                else:
                    # No fields to update, just return current item
                    item = self.get_item_by_name(request.name)
                    if item:
                        return item
                    else:
                        raise StorageError("Failed to retrieve item")

        except sqlite3.Error as e:
            log_error(self.logger, e, {"operation": "update_item", "name": request.name})
            raise StorageError(f"Database error: {e}") from e

    def delete_item(self, name: str) -> bool:
        """Delete an inventory item by name.

        Args:
            name: Name of the item to delete

        Returns:
            True if item was deleted, False if not found

        Raises:
            StorageError: If there's a database error
        """
        try:
            with get_db_connection(self.db_path) as conn:
                cursor = conn.execute(
                    "DELETE FROM inventory_items WHERE name = ?",
                    (name,)
                )
                conn.commit()

                deleted = cursor.rowcount > 0
                if deleted:
                    log_operation(self.logger, "delete_item", {"name": name})
                return deleted

        except sqlite3.Error as e:
            log_error(self.logger, e, {"operation": "delete_item", "name": name})
            raise StorageError(f"Database error: {e}") from e
