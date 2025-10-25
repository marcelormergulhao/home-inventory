"""Contract tests for CLI add command."""

import subprocess
import tempfile
from pathlib import Path


class TestCLIAddContract:
    """Contract tests for the CLI add command."""

    def test_add_item_success_contract(self):
        """Test successful addition of an item matches contract expectations."""
        with tempfile.TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "test.db"

            # Run CLI command
            result = subprocess.run([
                "python", "-m", "home_inventory.cli.__init__",
                "--db-path", str(db_path),
                "add",
                "--name", "Laptop",
                "--description", "Dell XPS 13",
                "--quantity", "1"
            ], capture_output=True, text=True, cwd="src")

            # Should succeed
            assert result.returncode == 0
            assert "Item 'Laptop' added successfully" in result.stdout

            # Check database was created and has data
            assert db_path.exists()

    def test_add_item_minimal_success_contract(self):
        """Test successful addition with minimal required parameters."""
        with tempfile.TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "test.db"

            result = subprocess.run([
                "python", "-m", "home_inventory.cli.__init__",
                "--db-path", str(db_path),
                "add",
                "--name", "Hammer",
                "--quantity", "1"
            ], capture_output=True, text=True, cwd="src")

            assert result.returncode == 0
            assert "Item 'Hammer' added successfully" in result.stdout

    def test_add_duplicate_item_contract(self):
        """Test adding duplicate item returns appropriate error."""
        with tempfile.TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "test.db"

            # Add first item
            result1 = subprocess.run([
                "python", "-m", "home_inventory.cli.__init__",
                "--db-path", str(db_path),
                "add",
                "--name", "Laptop",
                "--quantity", "1"
            ], capture_output=True, text=True, cwd="src")

            assert result1.returncode == 0

            # Try to add duplicate
            result2 = subprocess.run([
                "python", "-m", "home_inventory.cli.__init__",
                "--db-path", str(db_path),
                "add",
                "--name", "Laptop",
                "--quantity", "2"
            ], capture_output=True, text=True, cwd="src")

            assert result2.returncode != 0
            assert (("already exists" in result2.stdout.lower()) or ("already exists" in result2.stderr.lower()))

    def test_add_item_invalid_quantity_contract(self):
        """Test adding item with invalid quantity returns error."""
        with tempfile.TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "test.db"

            result = subprocess.run([
                "python", "-m", "home_inventory.cli.__init__",
                "--db-path", str(db_path),
                "add",
                "--name", "Laptop",
                "--quantity", "0"
            ], capture_output=True, text=True, cwd="src")

            assert result.returncode != 0
            assert (("error" in result.stdout.lower()) or ("error" in result.stderr.lower()))

    def test_add_item_empty_name_contract(self):
        """Test adding item with empty name returns error."""
        with tempfile.TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "test.db"

            result = subprocess.run([
                "python", "-m", "home_inventory.cli.__init__",
                "--db-path", str(db_path),
                "add",
                "--name", "",
                "--quantity", "1"
            ], capture_output=True, text=True, cwd="src")

            assert result.returncode != 0
            assert (("error" in result.stdout.lower()) or ("error" in result.stderr.lower()))

    def test_cli_help_contract(self):
        """Test CLI help displays correctly."""
        result = subprocess.run([
            "python", "-m", "home_inventory.cli.__init__", "add", "--help"
        ], capture_output=True, text=True, cwd="src")

        assert result.returncode == 0
        assert "--name" in result.stdout
        assert "--description" in result.stdout
        assert "--quantity" in result.stdout
