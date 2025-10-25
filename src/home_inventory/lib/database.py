"""Database connection and utilities for SQLite storage."""

import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Generator


class DatabaseError(Exception):
    """Base exception for database operations."""
    pass


class DatabaseConnectionError(DatabaseError):
    """Exception raised when database connection fails."""
    pass


class DatabaseInitializationError(DatabaseError):
    """Exception raised when database initialization fails."""
    pass


@contextmanager
def get_db_connection(db_path: str = "inventory.db") -> Generator[sqlite3.Connection, None, None]:
    """Context manager for database connections.

    Args:
        db_path: Path to the SQLite database file

    Yields:
        SQLite connection object

    Raises:
        DatabaseConnectionError: If connection cannot be established
    """
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row  # Enable column access by name
        conn.execute("PRAGMA foreign_keys = ON")  # Enable foreign key constraints
        yield conn
    except sqlite3.Error as e:
        raise DatabaseConnectionError(f"Failed to connect to database: {e}") from e
    finally:
        if conn:
            conn.close()


def initialize_database(db_path: str = "inventory.db") -> None:
    """Initialize the database with required tables and indexes.

    Args:
        db_path: Path to the SQLite database file

    Raises:
        DatabaseInitializationError: If database initialization fails
    """
    schema_sql = """
    CREATE TABLE IF NOT EXISTS inventory_items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE,
        description TEXT,
        quantity INTEGER NOT NULL CHECK (quantity > 0),
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );

    CREATE INDEX IF NOT EXISTS idx_inventory_name ON inventory_items(name);
    """

    try:
        with get_db_connection(db_path) as conn:
            conn.executescript(schema_sql)
            conn.commit()
    except sqlite3.Error as e:
        raise DatabaseInitializationError(f"Failed to initialize database: {e}") from e


def ensure_database_exists(db_path: str = "inventory.db") -> None:
    """Ensure the database exists and is properly initialized.

    This function can be called safely multiple times.

    Args:
        db_path: Path to the SQLite database file
    """
    db_file = Path(db_path)
    if not db_file.exists():
        initialize_database(db_path)
