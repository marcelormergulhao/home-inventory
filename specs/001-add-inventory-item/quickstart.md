# Quick Start: Add Inventory Item

## Prerequisites

- Python 3.11+
- Terminal/command-line access
- File system write permissions

## Installation

```bash
# Clone or navigate to the home-inventory project
cd /path/to/home-inventory

# Install dependencies (if any)
pip install click pydantic
```

## Basic Usage

### Adding Your First Item

```bash
# Add a laptop to inventory
python -m home_inventory.cli add --name "Laptop" --description "Dell XPS 13" --quantity 1

# Output: Item 'Laptop' added successfully
```

### Adding Multiple Items

```bash
# Add various household items
python -m home_inventory.cli add --name "Coffee Maker" --description "Drip coffee machine" --quantity 1
python -m home_inventory.cli add --name "Bookshelf" --quantity 3
python -m home_inventory.cli add --name "Garden Hose" --description "50ft expandable hose" --quantity 1
```

## Command Options

- `--name` (required): Unique name for the item
- `--description` (optional): Description of the item
- `--quantity` (required): Number of items (must be positive integer)

## Examples

### Success Cases

```bash
# Minimal required parameters
python -m home_inventory.cli add --name "Hammer" --quantity 1
# Output: Item 'Hammer' added successfully

# With description
python -m home_inventory.cli add --name "Screwdriver Set" --description "Phillips and flathead" --quantity 5
# Output: Item 'Screwdriver Set' added successfully
```

### Error Cases

```bash
# Missing required parameter
python -m home_inventory.cli add --name "Drill"
# Output: Error: --quantity is required

# Invalid quantity
python -m home_inventory.cli add --name "Saw" --quantity 0
# Output: Error: quantity must be positive

# Duplicate name
python -m home_inventory.cli add --name "Hammer" --quantity 2
# Output: Error: Item 'Hammer' already exists
```

## Data Storage

- Items are stored in a local SQLite database (`inventory.db`)
- Database is created automatically on first use
- Data persists between command executions

## Next Steps

- View inventory: Learn how to list existing items
- Update items: Modify quantities or descriptions
- Remove items: Delete items from inventory
- Export data: Generate reports or backups

## Troubleshooting

- **Permission denied**: Ensure write access to the current directory
- **Module not found**: Verify Python path and dependencies
- **Database locked**: Close other instances of the application

## Getting Help

```bash
# View all available commands
python -m home_inventory.cli --help

# View add command help
python -m home_inventory.cli add --help