"""Contract tests for CLI update command."""

import subprocess
import tempfile
from pathlib import Path


class TestCLIUpdateContract:
    """Contract tests for the CLI update command."""

    def test_update_item_success_contract(self):
        """Test successful update of an existing item matches contract expectations."""
        with tempfile.TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "test.db"

            # First add an item
            add_result = subprocess.run([
                "python", "-m", "home_inventory.cli.__init__",
                "--db-path", str(db_path),
                "add",
                "--name", "Laptop",
                "--description", "Dell XPS 13",
                "--quantity", "1"
            ], capture_output=True, text=True, cwd="src")

            assert add_result.returncode == 0

            # Now update it
            result = subprocess.run([
                "python", "-m", "home_inventory.cli.__init__",
                "--db-path", str(db_path),
                "update",
                "--name", "Laptop",
                "--description", "Updated Dell XPS 13",
                "--quantity", "2"
            ], capture_output=True, text=True, cwd="src")

            # Should succeed
            assert result.returncode == 0
            assert "Item 'Laptop' updated successfully" in result.stdout

    def test_update_item_minimal_success_contract(self):
        """Test successful update with minimal required parameters."""
        with tempfile.TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "test.db"

            # First add an item
            add_result = subprocess.run([
                "python", "-m", "home_inventory.cli.__init__",
                "--db-path", str(db_path),
                "add",
                "--name", "Hammer",
                "--quantity", "1"
            ], capture_output=True, text=True, cwd="src")

            assert add_result.returncode == 0

            # Update quantity only
            result = subprocess.run([
                "python", "-m", "home_inventory.cli.__init__",
                "--db-path", str(db_path),
                "update",
                "--name", "Hammer",
                "--quantity", "5"
            ], capture_output=True, text=True, cwd="src")

            assert result.returncode == 0
            assert "Item 'Hammer' updated successfully" in result.stdout

    def test_update_nonexistent_item_contract(self):
        """Test updating non-existent item returns appropriate error."""
        with tempfile.TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "test.db"

            result = subprocess.run([
                "python", "-m", "home_inventory.cli.__init__",
                "--db-path", str(db_path),
                "update",
                "--name", "NonExistent",
                "--quantity", "2"
            ], capture_output=True, text=True, cwd="src")

            assert result.returncode != 0
            assert (("not found" in result.stdout.lower()) or
                   ("not found" in result.stderr.lower()) or
                   ("does not exist" in result.stdout.lower()) or
                   ("does not exist" in result.stderr.lower()))

    def test_update_item_invalid_quantity_contract(self):
        """Test updating item with invalid quantity returns error."""
        with tempfile.TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "test.db"

            # First add an item
            add_result = subprocess.run([
                "python", "-m", "home_inventory.cli.__init__",
                "--db-path", str(db_path),
                "add",
                "--name", "Laptop",
                "--quantity", "1"
            ], capture_output=True, text=True, cwd="src")

            assert add_result.returncode == 0

            # Try invalid quantity
            result = subprocess.run([
                "python", "-m", "home_inventory.cli.__init__",
                "--db-path", str(db_path),
                "update",
                "--name", "Laptop",
                "--quantity", "0"
            ], capture_output=True, text=True, cwd="src")

            assert result.returncode != 0
            assert (("error" in result.stdout.lower()) or ("error" in result.stderr.lower()))

    def test_update_item_empty_name_contract(self):
        """Test updating item with empty name returns error."""
        with tempfile.TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "test.db"

            # First add an item
            add_result = subprocess.run([
                "python", "-m", "home_inventory.cli.__init__",
                "--db-path", str(db_path),
                "add",
                "--name", "Laptop",
                "--quantity", "1"
            ], capture_output=True, text=True, cwd="src")

            assert add_result.returncode == 0

            # Try empty name
            result = subprocess.run([
                "python", "-m", "home_inventory.cli.__init__",
                "--db-path", str(db_path),
                "update",
                "--name", "",
                "--quantity", "1"
            ], capture_output=True, text=True, cwd="src")

            assert result.returncode != 0
            assert (("error" in result.stdout.lower()) or ("error" in result.stderr.lower()))

    def test_cli_update_help_contract(self):
        """Test CLI update help displays correctly."""
        result = subprocess.run([
            "python", "-m", "home_inventory.cli.__init__", "update", "--help"
        ], capture_output=True, text=True, cwd="src")

        assert result.returncode == 0
        assert "--name" in result.stdout
        assert "--description" in result.stdout
        assert "--quantity" in result.stdout
