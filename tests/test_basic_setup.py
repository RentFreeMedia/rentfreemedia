"""
Basic infrastructure validation tests.

These tests validate the testing infrastructure without requiring full Django app loading.
"""

import pytest
import sys
import importlib
from pathlib import Path


def test_pytest_working():
    """Test that pytest is working correctly."""
    assert True


def test_python_version():
    """Test that Python version is compatible."""
    assert sys.version_info >= (3, 8)


def test_poetry_dependencies_installed():
    """Test that key dependencies are installed."""
    required_packages = [
        'pytest',
        'pytest_cov', 
        'pytest_mock',
        'django',
        'coverage'
    ]
    
    for package in required_packages:
        try:
            importlib.import_module(package)
        except ImportError:
            pytest.fail(f"Required package {package} not installed")


def test_project_structure():
    """Test that project structure is correct."""
    project_root = Path(__file__).parent.parent
    
    # Check for key directories
    assert (project_root / 'tests').exists()
    assert (project_root / 'tests' / 'unit').exists()
    assert (project_root / 'tests' / 'integration').exists()
    assert (project_root / 'rentfree').exists()
    
    # Check for key files
    assert (project_root / 'pyproject.toml').exists()
    assert (project_root / 'tests' / 'conftest.py').exists()
    assert (project_root / 'tests' / '__init__.py').exists()


def test_coverage_available():
    """Test that coverage reporting is available."""
    try:
        import coverage
        assert hasattr(coverage, 'Coverage')
    except ImportError:
        pytest.fail("Coverage package not available")


def test_mock_available():
    """Test that mocking is available."""
    from unittest.mock import Mock, MagicMock, patch
    
    # Test basic mock functionality
    mock = Mock()
    mock.return_value = "test"
    assert mock() == "test"
    
    # Test MagicMock
    magic_mock = MagicMock()
    magic_mock.method.return_value = "magic"
    assert magic_mock.method() == "magic"


def test_pytest_fixtures(mocker):
    """Test that pytest-mock is working."""
    mock_func = mocker.Mock(return_value="mocked")
    assert mock_func() == "mocked"


@pytest.mark.unit
def test_unit_marker():
    """Test that unit marker works."""
    assert True


@pytest.mark.integration 
def test_integration_marker():
    """Test that integration marker works."""
    assert True


@pytest.mark.slow
def test_slow_marker():
    """Test that slow marker works."""
    assert True


def test_temp_dir_fixture(tmp_path):
    """Test that temporary directory fixtures work."""
    assert tmp_path.exists()
    assert tmp_path.is_dir()
    
    test_file = tmp_path / "test.txt"
    test_file.write_text("test content")
    assert test_file.read_text() == "test content"


def test_pyproject_configuration():
    """Test that pyproject.toml is properly configured."""
    project_root = Path(__file__).parent.parent
    pyproject_file = project_root / 'pyproject.toml'
    
    assert pyproject_file.exists()
    
    content = pyproject_file.read_text()
    
    # Check for key sections
    assert '[tool.poetry]' in content
    assert '[tool.pytest.ini_options]' in content
    assert '[tool.coverage.run]' in content
    assert '[tool.coverage.report]' in content
    
    # Check for test dependencies
    assert 'pytest' in content
    assert 'pytest-cov' in content
    assert 'pytest-mock' in content


class TestInfrastructureCompatibility:
    """Test class to validate test class functionality."""
    
    def test_class_based_tests(self):
        """Test that class-based tests work."""
        assert True
    
    def test_setup_method_available(self):
        """Test that setup methods work.""" 
        self.value = "test"
        assert hasattr(self, 'value')
        assert self.value == "test"