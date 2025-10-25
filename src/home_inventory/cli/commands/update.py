"""CLI command for updating inventory items."""

import click
from pydantic import ValidationError as PydanticValidationError

from home_inventory.lib.errors import ItemNotFoundError, StorageError, ValidationError
from home_inventory.models.inventory_item import UpdateItemRequest
from home_inventory.services.inventory_service import InventoryService


@click.command()
@click.option('--name', '-n', required=True, help='Name of the item to update')
@click.option('--description', '-d', help='Updated description of the item')
@click.option('--quantity', '-q', type=int, help='Updated quantity of items (must be positive)')
@click.pass_context
def update(ctx: click.Context, name: str, description: str, quantity: int) -> None:
    """Update an existing item in the inventory.

    Example:
        home-inventory update --name "Laptop" --description "Updated Dell XPS 13" --quantity 2
    """
    try:
        # Create request object
        request = UpdateItemRequest(
            name=name,
            description=description,
            quantity=quantity
        )

        # Get database path from context
        db_path = ctx.obj.get('db_path', 'inventory.db')

        # Create service and update item
        service = InventoryService(db_path)
        item = service.update_item(request)

        # Output success message
        if item.description:
            click.echo(f"Item '{item.name}' updated successfully (quantity: {item.quantity}, description: {item.description})")
        else:
            click.echo(f"Item '{item.name}' updated successfully (quantity: {item.quantity})")

    except ItemNotFoundError as e:
        click.echo(f"Error: {e}", err=True)
        ctx.exit(1)
    except ValidationError as e:
        # Provide user-friendly validation error messages
        if "name cannot be empty" in str(e).lower():
            click.echo("Error: Item name cannot be empty. Please provide a valid name.", err=True)
        elif "quantity" in str(e).lower() and ("minimum" in str(e).lower() or "positive" in str(e).lower()):
            click.echo("Error: Quantity must be a positive number greater than zero.", err=True)
        elif "cannot exceed" in str(e).lower():
            click.echo("Error: Quantity cannot exceed 999,999 items.", err=True)
        elif "cannot be longer than" in str(e).lower():
            click.echo("Error: Item name cannot be longer than 255 characters.", err=True)
        else:
            click.echo(f"Error: Invalid input - {e}", err=True)
        ctx.exit(1)
    except StorageError as e:
        click.echo(f"Error: Database error - {e}", err=True)
        ctx.exit(1)
    except PydanticValidationError as e:
        # Handle Pydantic validation errors that occur during request creation
        error_messages = []
        for error in e.errors():
            field = error['loc'][0] if error['loc'] else 'unknown'
            msg = error['msg']

            if field == 'name':
                if 'string_too_short' in msg or 'empty' in msg.lower() or 'at least 1 character' in msg:
                    error_messages.append("Error: Item name cannot be empty. Please provide a valid name.")
                elif 'string_too_long' in msg:
                    error_messages.append("Error: Item name cannot be longer than 255 characters.")
                else:
                    error_messages.append(f"Error: Invalid name - {msg}")
            elif field == 'quantity':
                if 'greater_than' in msg or 'should be greater than 0' in msg:
                    error_messages.append("Error: Quantity must be a positive number greater than zero.")
                elif 'less_than_equal' in msg:
                    error_messages.append("Error: Quantity cannot exceed 999,999 items.")
                elif 'int_parsing' in msg:
                    error_messages.append("Error: Quantity must be a valid integer.")
                else:
                    error_messages.append(f"Error: Invalid quantity - {msg}")
            elif field == 'description':
                if 'string_too_long' in msg:
                    error_messages.append("Error: Description cannot be longer than 1000 characters.")
                else:
                    error_messages.append(f"Error: Invalid description - {msg}")
            else:
                error_messages.append(f"Error: {field} - {msg}")

        # Output all error messages
        for msg in error_messages:
            click.echo(msg, err=True)
        ctx.exit(1)
    except Exception as e:
        # Catch any other unexpected errors
        click.echo(f"Error: Unexpected error - {e}", err=True)
        ctx.exit(1)
