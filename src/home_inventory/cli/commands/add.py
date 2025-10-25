"""CLI command for adding inventory items."""

import click

from home_inventory.lib.errors import DuplicateItemError, StorageError, ValidationError
from home_inventory.models.inventory_item import AddItemRequest
from home_inventory.services.inventory_service import InventoryService


@click.command()
@click.option('--name', '-n', required=True, help='Name of the item (must be unique)')
@click.option('--description', '-d', help='Optional description of the item')
@click.option('--quantity', '-q', required=True, type=int, help='Quantity of items (must be positive)')
@click.pass_context
def add(ctx: click.Context, name: str, description: str, quantity: int) -> None:
    """Add a new item to the inventory.

    Example:
        home-inventory add --name "Laptop" --description "Dell XPS 13" --quantity 1
    """
    try:
        # Create request object
        request = AddItemRequest(
            name=name,
            description=description,
            quantity=quantity
        )

        # Get database path from context
        db_path = ctx.obj.get('db_path', 'inventory.db')

        # Create service and add item
        service = InventoryService(db_path)
        item = service.add_item(request)

        # Output success message
        if item.description:
            click.echo(f"Item '{item.name}' added successfully (quantity: {item.quantity}, description: {item.description})")
        else:
            click.echo(f"Item '{item.name}' added successfully (quantity: {item.quantity})")

    except DuplicateItemError as e:
        click.echo(f"Error: {e}", err=True)
        ctx.exit(1)
    except ValidationError as e:
        click.echo(f"Error: {e}", err=True)
        ctx.exit(1)
    except StorageError as e:
        click.echo(f"Error: Database error - {e}", err=True)
        ctx.exit(1)
    except Exception as e:
        click.echo(f"Error: Unexpected error - {e}", err=True)
        ctx.exit(1)
