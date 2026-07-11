import pytest
import sys
import os

# Mock ursina before it's imported so it doesn't try to open a window during CI
from unittest.mock import MagicMock
sys.modules['ursina'] = MagicMock()
sys.modules['ursina.prefabs'] = MagicMock()
sys.modules['ursina.prefabs.first_person_controller'] = MagicMock()

def test_import_main():
    import main
    # Ensure create_app exists and is callable
    assert callable(main.create_app)

def test_create_app():
    import main
    # We can't actually run create_app() purely headless without setting up ursina properly
    # for testing, but we can verify it parses and runs through our mock.
    app, ground, sky, player, gun, obstacles, event_handler = main.create_app()
    assert len(obstacles) == 20
