"""CLI interface for home inventory management."""

import click

from home_inventory.lib.logging import setup_logging

# Import and register commands
from .commands.add import add
from .commands.update import update


@click.group()
@click.option('--verbose', '-v', is_flag=True, help='Enable verbose logging')
@click.option('--db-path', default='inventory.db', help='Path to database file')
@click.pass_context
def main(ctx: click.Context, verbose: bool, db_path: str) -> None:
    """Home Inventory Management CLI.

    Manage your home inventory items from the command line.
    """
    # Setup logging
    level = 10 if verbose else 20  # DEBUG if verbose, INFO otherwise
    setup_logging(level=level)

    # Store common context
    ctx.ensure_object(dict)
    ctx.obj['db_path'] = db_path


main.add_command(add)
main.add_command(update)

if __name__ == '__main__':
    main()
