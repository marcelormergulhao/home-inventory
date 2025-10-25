# Home Inventory Management

A command-line tool for managing home inventory items with persistent SQLite storage.

## Features

- Add inventory items with name, description, and quantity
- Persistent storage using SQLite database
- CLI interface with clear error messages
- Data validation and business rule enforcement
- Duplicate item prevention
- Structured logging and error handling

## Installation

```bash
pip install -e .
```

## Quick Start

```bash
# Add your first item
home-inventory add --name "Laptop" --description "Dell XPS 13" --quantity 1

# Add another item (minimal parameters)
home-inventory add --name "Hammer" --quantity 1

# List all items (future feature)
home-inventory list
```

## CLI Commands

### Add Item

```bash
home-inventory add --name "Item Name" --description "Optional description" --quantity 5
```

**Parameters:**
- `--name` (required): Unique name for the item
- `--description` (optional): Description of the item
- `--quantity` (required): Positive integer quantity

**Examples:**
```bash
# Full parameters
home-inventory add --name "Coffee Maker" --description "Drip coffee machine" --quantity 1

# Minimal parameters
home-inventory add --name "Screwdriver Set" --quantity 10
```

## Error Handling

The tool provides clear error messages for common issues:

```bash
# Duplicate item
home-inventory add --name "Laptop" --quantity 1
# Output: Error: Item 'Laptop' already exists

# Invalid quantity
home-inventory add --name "Drill" --quantity -1
# Output: Error: quantity must be positive
```

## Data Storage

- Items are stored in a local SQLite database (`inventory.db`)
- Database is created automatically on first use
- Data persists between command executions

## Development

### Prerequisites

- Python 3.11+
- Dependencies: click, pydantic

### Testing

```bash
# Run all tests
PYTHONPATH=src pytest -v

# Run specific test categories
PYTHONPATH=src pytest -v tests/unit/
PYTHONPATH=src pytest -v tests/integration/
PYTHONPATH=src pytest -v tests/contract/
```

### Code Quality

```bash
# Lint code
ruff check .

# Format code
ruff format .
```

## Architecture

The project follows a library-first architecture with clear separation of concerns:

- `src/home_inventory/models/`: Data models and validation
- `src/home_inventory/services/`: Business logic and data persistence
- `src/home_inventory/cli/`: Command-line interface
- `src/home_inventory/lib/`: Shared utilities (database, logging, errors)

## Contributing

1. Follow test-first development (write tests before implementation)
2. Ensure all tests pass
3. Run linting and formatting before committing
4. Update documentation for new features