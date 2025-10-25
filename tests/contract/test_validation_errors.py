"""Contract tests for validation error responses."""

import subprocess
import tempfile
from pathlib import Path


class TestValidationErrorsContract:
    """Contract tests for validation error handling."""

    def test_empty_name_error_contract(self):
        """Test error response for empty name matches contract."""
        with tempfile.TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "test.db"

            result = subprocess.run([
                "python", "-m", "home_inventory.cli",
                "--db-path", str(db_path),
                "add",
                "--name", "",
                "--quantity", "1"
            ], capture_output=True, text=True)

            # Should fail with validation error
            assert result.returncode != 0
            # Should contain error message as per contract - checking for validation error
            assert (("invalid input" in result.stderr.lower()) or
                    ("validation error" in result.stderr.lower()) or
                    ("error:" in result.stderr.lower() and "check your parameters" in result.stderr.lower()))

    def test_negative_quantity_error_contract(self):
        """Test error response for negative quantity matches contract."""
        with tempfile.TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "test.db"

            result = subprocess.run([
                "python", "-m", "home_inventory.cli",
                "--db-path", str(db_path),
                "add",
                "--name", "Test Item",
                "--quantity", "-1"
            ], capture_output=True, text=True)

            # Should fail with validation error
            assert result.returncode != 0
            # Should contain error message about quantity
            assert (("invalid input" in result.stderr.lower()) or
                    ("validation error" in result.stderr.lower()) or
                    ("error:" in result.stderr.lower() and "check your parameters" in result.stderr.lower()))

    def test_zero_quantity_error_contract(self):
        """Test error response for zero quantity matches contract."""
        with tempfile.TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "test.db"

            result = subprocess.run([
                "python", "-m", "home_inventory.cli",
                "--db-path", str(db_path),
                "add",
                "--name", "Test Item",
                "--quantity", "0"
            ], capture_output=True, text=True)

            # Should fail with validation error
            assert result.returncode != 0
            # Should contain error message about quantity
            assert (("invalid input" in result.stderr.lower()) or
                    ("validation error" in result.stderr.lower()) or
                    ("error:" in result.stderr.lower() and "check your parameters" in result.stderr.lower()))

    def test_duplicate_name_error_contract(self):
        """Test error response for duplicate name matches contract."""
        with tempfile.TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "test.db"

            # Add first item
            result1 = subprocess.run([
                "python", "-m", "home_inventory.cli",
                "--db-path", str(db_path),
                "add",
                "--name", "Duplicate Item",
                "--quantity", "1"
            ], capture_output=True, text=True)

            assert result1.returncode == 0

            # Try duplicate
            result2 = subprocess.run([
                "python", "-m", "home_inventory.cli",
                "--db-path", str(db_path),
                "add",
                "--name", "Duplicate Item",
                "--quantity", "2"
            ], capture_output=True, text=True)

            # Should fail with conflict error
            assert result2.returncode != 0
            # Should contain duplicate/conflict error message
            assert (("already exists" in result2.stdout.lower()) or
                    ("already exists" in result2.stderr.lower()) or
                    ("duplicate" in result2.stdout.lower()) or
                    ("duplicate" in result2.stderr.lower()) or
                    ("conflict" in result2.stdout.lower()) or
                    ("conflict" in result2.stderr.lower()) or
                    ("unique constraint" in result2.stderr.lower()))

    def test_missing_quantity_parameter_contract(self):
        """Test error response for missing required quantity parameter."""
        with tempfile.TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "test.db"

            result = subprocess.run([
                "python", "-m", "home_inventory.cli",
                "--db-path", str(db_path),
                "add",
                "--name", "Test Item"
                # Missing --quantity
            ], capture_output=True, text=True)

            # Should fail due to missing required parameter
            assert result.returncode != 0

    def test_missing_name_parameter_contract(self):
        """Test error response for missing required name parameter."""
        with tempfile.TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "test.db"

            result = subprocess.run([
                "python", "-m", "home_inventory.cli",
                "--db-path", str(db_path),
                "add",
                "--quantity", "1"
                # Missing --name
            ], capture_output=True, text=True)

            # Should fail due to missing required parameter
            assert result.returncode != 0

    def test_invalid_quantity_type_contract(self):
        """Test error response for non-integer quantity."""
        with tempfile.TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "test.db"

            result = subprocess.run([
                "python", "-m", "home_inventory.cli",
                "--db-path", str(db_path),
                "add",
                "--name", "Test Item",
                "--quantity", "not-a-number"
            ], capture_output=True, text=True)

            # Should fail with validation error
            assert result.returncode != 0
            # Should contain error about quantity type
            assert (("invalid value" in result.stderr.lower() and "integer" in result.stderr.lower()) or
                    ("not a valid integer" in result.stderr.lower()))
