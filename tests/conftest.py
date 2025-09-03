"""
Shared pytest fixtures and configuration for the RentFree Media test suite.

This module provides common fixtures that can be used across all test modules,
including database setup, user fixtures, temporary directories, and mock configurations.
"""

import os
import tempfile
from pathlib import Path
from typing import Generator, Any

import pytest
from django.conf import settings
from django.test import Client
from django.contrib.auth import get_user_model
from django.core.management import call_command
from unittest.mock import Mock, MagicMock

# Ensure Django is properly configured for testing
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "website.settings.test")

try:
    import django
    django.setup()
except ImportError:
    pass


User = get_user_model()


@pytest.fixture(scope="session")
def django_db_setup(django_db_setup, django_db_blocker):
    """
    Set up the test database with initial data.
    
    This fixture runs once per test session and ensures the database
    is properly initialized with any required fixtures or migrations.
    """
    with django_db_blocker.unblock():
        # Load any initial data fixtures here if needed
        pass


@pytest.fixture
def temp_dir() -> Generator[Path, None, None]:
    """
    Provide a temporary directory for test files.
    
    Yields:
        Path: A temporary directory that's automatically cleaned up after the test.
    """
    with tempfile.TemporaryDirectory() as tmpdir:
        yield Path(tmpdir)


@pytest.fixture
def temp_file(temp_dir: Path) -> Generator[Path, None, None]:
    """
    Provide a temporary file for testing.
    
    Args:
        temp_dir: The temporary directory fixture.
        
    Yields:
        Path: A temporary file path within the temporary directory.
    """
    temp_file_path = temp_dir / "test_file.txt"
    temp_file_path.write_text("Test content")
    yield temp_file_path


@pytest.fixture
def client() -> Client:
    """
    Provide a Django test client.
    
    Returns:
        Client: A Django test client for making HTTP requests in tests.
    """
    return Client()


@pytest.fixture
def admin_user(db) -> User:
    """
    Create an admin user for testing.
    
    Args:
        db: The database fixture.
        
    Returns:
        User: An admin user instance.
    """
    return User.objects.create_superuser(
        username="admin",
        email="admin@example.com",
        password="testpassword123"
    )


@pytest.fixture
def regular_user(db) -> User:
    """
    Create a regular user for testing.
    
    Args:
        db: The database fixture.
        
    Returns:
        User: A regular user instance.
    """
    return User.objects.create_user(
        username="testuser",
        email="test@example.com",
        password="testpassword123"
    )


@pytest.fixture
def staff_user(db) -> User:
    """
    Create a staff user for testing.
    
    Args:
        db: The database fixture.
        
    Returns:
        User: A staff user instance.
    """
    return User.objects.create_user(
        username="staffuser",
        email="staff@example.com",
        password="testpassword123",
        is_staff=True
    )


@pytest.fixture
def authenticated_client(client: Client, regular_user: User) -> Client:
    """
    Provide a Django test client with an authenticated user.
    
    Args:
        client: The test client fixture.
        regular_user: The regular user fixture.
        
    Returns:
        Client: A test client with an authenticated user.
    """
    client.force_login(regular_user)
    return client


@pytest.fixture
def admin_client(client: Client, admin_user: User) -> Client:
    """
    Provide a Django test client with an authenticated admin user.
    
    Args:
        client: The test client fixture.
        admin_user: The admin user fixture.
        
    Returns:
        Client: A test client with an authenticated admin user.
    """
    client.force_login(admin_user)
    return client


@pytest.fixture
def mock_settings(mocker) -> Mock:
    """
    Provide a mock for Django settings.
    
    Args:
        mocker: The pytest-mock mocker fixture.
        
    Returns:
        Mock: A mock object for Django settings.
    """
    return mocker.patch("django.conf.settings")


@pytest.fixture
def mock_cache(mocker) -> Mock:
    """
    Provide a mock for Django cache.
    
    Args:
        mocker: The pytest-mock mocker fixture.
        
    Returns:
        Mock: A mock object for Django cache.
    """
    return mocker.patch("django.core.cache.cache")


@pytest.fixture
def mock_email_backend(mocker) -> Mock:
    """
    Provide a mock for Django email backend.
    
    Args:
        mocker: The pytest-mock mocker fixture.
        
    Returns:
        Mock: A mock object for email backend.
    """
    return mocker.patch("django.core.mail.send_mail")


@pytest.fixture
def mock_storage(mocker) -> Mock:
    """
    Provide a mock for Django storage backend.
    
    Args:
        mocker: The pytest-mock mocker fixture.
        
    Returns:
        Mock: A mock object for storage backend.
    """
    return mocker.patch("django.core.files.storage.default_storage")


@pytest.fixture
def sample_image_data() -> bytes:
    """
    Provide sample image data for testing image uploads.
    
    Returns:
        bytes: Sample PNG image data.
    """
    # Minimal PNG image data (1x1 pixel transparent PNG)
    return (
        b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01"
        b"\x08\x06\x00\x00\x00\x1f\x15\xc4\x89\x00\x00\x00\nIDATx\x9cc\x00\x01"
        b"\x00\x00\x05\x00\x01\x0c\n\x0c\x00\x00\x00\x00IEND\xaeB`\x82"
    )


@pytest.fixture
def mock_stripe(mocker) -> Mock:
    """
    Provide a mock for Stripe API calls.
    
    Args:
        mocker: The pytest-mock mocker fixture.
        
    Returns:
        Mock: A mock object for Stripe API.
    """
    stripe_mock = MagicMock()
    mocker.patch("stripe.Customer", stripe_mock.Customer)
    mocker.patch("stripe.PaymentIntent", stripe_mock.PaymentIntent)
    mocker.patch("stripe.Subscription", stripe_mock.Subscription)
    return stripe_mock


@pytest.fixture
def mock_wagtail_cache(mocker) -> Mock:
    """
    Provide a mock for Wagtail cache operations.
    
    Args:
        mocker: The pytest-mock mocker fixture.
        
    Returns:
        Mock: A mock object for Wagtail cache.
    """
    return mocker.patch("wagtailcache.cache.clear_cache")


# Note: When using Django tests, enable database access with @pytest.mark.django_db
# or set DJANGO_SETTINGS_MODULE environment variable


@pytest.fixture
def django_assert_num_queries():
    """
    Provide Django's assertNumQueries context manager for testing database queries.
    
    This is a wrapper around Django's TestCase.assertNumQueries functionality
    that can be used in pytest tests.
    """
    from django.test import TestCase
    from django.test.utils import override_settings
    
    class QueryCounter(TestCase):
        pass
    
    return QueryCounter().assertNumQueries


# Custom markers for test organization
def pytest_configure(config):
    """Configure custom pytest markers."""
    config.addinivalue_line(
        "markers", "unit: mark test as a unit test"
    )
    config.addinivalue_line(
        "markers", "integration: mark test as an integration test"
    )
    config.addinivalue_line(
        "markers", "slow: mark test as slow running"
    )


@pytest.fixture(scope="session", autouse=True)
def collect_static():
    """
    Ensure Django's static files are collected for testing.
    
    This fixture runs once per test session to ensure that static files
    are available for tests that need them.
    """
    # Only collect static files if in test environment
    if hasattr(settings, "TESTING") and settings.TESTING:
        try:
            call_command("collectstatic", "--noinput", verbosity=0)
        except Exception:
            # Ignore errors if collectstatic fails (e.g., missing static files)
            pass