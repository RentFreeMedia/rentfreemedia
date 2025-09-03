"""
Infrastructure validation tests.

These tests verify that the testing infrastructure is properly set up
and working correctly. They serve as validation that the test environment
is configured properly.
"""

import pytest
from django.test import TestCase
from django.contrib.auth import get_user_model
from django.conf import settings
from pathlib import Path


User = get_user_model()


class TestInfrastructure:
    """Test that the testing infrastructure is working properly."""
    
    def test_pytest_is_working(self):
        """Test that pytest is working correctly."""
        assert True
    
    def test_django_settings_configured(self):
        """Test that Django settings are properly configured for testing."""
        assert hasattr(settings, 'TESTING')
        assert settings.TESTING is True
        assert settings.DEBUG is False
    
    def test_database_connection(self):
        """Test that database connection is working."""
        # This test will fail if database setup is broken
        user_count = User.objects.count()
        assert user_count >= 0
    
    def test_fixtures_available(self, regular_user, admin_user):
        """Test that pytest fixtures are available and working."""
        assert regular_user is not None
        assert admin_user is not None
        assert regular_user.username == "testuser"
        assert admin_user.is_superuser is True
    
    def test_temp_dir_fixture(self, temp_dir):
        """Test that temporary directory fixture works."""
        assert temp_dir.exists()
        assert temp_dir.is_dir()
        
        # Create a test file
        test_file = temp_dir / "test.txt"
        test_file.write_text("test content")
        assert test_file.read_text() == "test content"
    
    def test_temp_file_fixture(self, temp_file):
        """Test that temporary file fixture works."""
        assert temp_file.exists()
        assert temp_file.is_file()
        assert "Test content" in temp_file.read_text()
    
    def test_client_fixture(self, client):
        """Test that Django client fixture works."""
        # This should not raise an exception
        response = client.get('/')
        # We expect either a successful response or a redirect,
        # but not a server error
        assert response.status_code < 500
    
    def test_authenticated_client_fixture(self, authenticated_client):
        """Test that authenticated client fixture works."""
        # The client should have a user attached
        assert hasattr(authenticated_client, 'session')
    
    @pytest.mark.unit
    def test_unit_marker(self):
        """Test that unit test markers work."""
        assert True
    
    @pytest.mark.integration
    def test_integration_marker(self):
        """Test that integration test markers work."""
        assert True
    
    @pytest.mark.slow
    def test_slow_marker(self):
        """Test that slow test markers work."""
        assert True


class DjangoTestCaseInfrastructure(TestCase):
    """Test that Django TestCase still works alongside pytest."""
    
    def test_django_testcase_works(self):
        """Test that Django TestCase is still functional."""
        self.assertTrue(True)
    
    def test_user_model_accessible(self):
        """Test that user model is accessible in Django TestCase."""
        user = User.objects.create_user(
            username='django_test_user',
            email='django@test.com',
            password='testpass123'
        )
        self.assertEqual(user.username, 'django_test_user')
        self.assertTrue(user.check_password('testpass123'))


def test_coverage_integration():
    """Test that coverage integration is working."""
    # This is a simple test to ensure coverage is tracking
    def dummy_function():
        return "covered"
    
    result = dummy_function()
    assert result == "covered"


def test_mock_functionality(mocker):
    """Test that pytest-mock is working."""
    # Mock a simple function
    mock_function = mocker.Mock(return_value="mocked")
    
    result = mock_function()
    assert result == "mocked"
    mock_function.assert_called_once()


@pytest.mark.django_db
def test_database_transactions():
    """Test that database transactions work properly in tests."""
    initial_count = User.objects.count()
    
    # Create a user
    User.objects.create_user(
        username='transaction_test',
        email='transaction@test.com',
        password='testpass123'
    )
    
    # Verify the user was created
    assert User.objects.count() == initial_count + 1
    
    # This user should be cleaned up automatically after the test