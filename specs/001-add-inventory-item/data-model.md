# Data Model: Add Inventory Item

## Entities

### InventoryItem
Represents a physical item in the home inventory system.

**Attributes:**
- `id`: Integer (auto-incrementing primary key)
- `name`: String (unique, required, non-empty)
- `description`: String (optional, can be empty)
- `quantity`: Integer (required, positive)
- `created_at`: DateTime (auto-generated)
- `updated_at`: DateTime (auto-updated on changes)

**Validation Rules:**
- `name`: Must be non-empty string, unique across all items, trimmed of whitespace
- `description`: Optional text field, no length limit specified
- `quantity`: Must be positive integer (>= 1)

**Relationships:**
- None (single entity system)

**State Transitions:**
- Creation: New item with initial quantity
- Update: Modify quantity or description (name cannot be changed due to uniqueness)

**Business Rules:**
- Duplicate names not allowed
- Quantity must be positive integer
- Updates preserve existing data except specified fields

## Database Schema

```sql
CREATE TABLE inventory_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    description TEXT,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_inventory_name ON inventory_items(name);
```

## Data Flow

1. **Input Validation**: CLI arguments validated against business rules
2. **Data Transformation**: Raw inputs converted to typed model
3. **Persistence**: Validated data stored in SQLite with transaction
4. **Response**: Success/error returned to CLI user

## Edge Cases Handled

- Empty or whitespace-only names
- Negative or zero quantities
- Very long descriptions (SQLite TEXT handles unlimited length)
- Concurrent access (SQLite handles locking)
- Storage full conditions (SQLite will raise appropriate errors)