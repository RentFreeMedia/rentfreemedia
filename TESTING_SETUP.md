# Testing Infrastructure Setup Guide

This project now has a comprehensive testing infrastructure set up with Poetry, pytest, and coverage reporting.

## Quick Start

### Running Tests

```bash
# Run all tests (basic infrastructure tests)
poetry run pytest

# Run with coverage
poetry run pytest --cov=rentfree

# Run specific test file
poetry run pytest tests/test_basic_setup.py

# Run with Django support (when Django settings are working)
DJANGO_SETTINGS_MODULE=website.settings.test poetry run pytest

# Run tests by marker
poetry run pytest -m unit
poetry run pytest -m integration
poetry run pytest -m slow
```

### Test Commands

```bash
# Alternative commands (same as above)
poetry run python -m pytest tests/

# Without coverage
poetry run pytest --no-cov
```

## Project Structure

```
tests/
├── __init__.py
├── conftest.py              # Shared fixtures and configuration
├── unit/                    # Unit tests
│   └── __init__.py
├── integration/             # Integration tests
│   └── __init__.py
├── test_basic_setup.py      # Basic infrastructure validation
└── test_infrastructure.py  # Django-specific validation (WIP)
```

## Configuration Files

### pyproject.toml
- **Poetry dependencies**: All project dependencies managed through Poetry
- **Test dependencies**: pytest, pytest-cov, pytest-mock, pytest-django
- **pytest configuration**: Test discovery, coverage settings, markers
- **Coverage settings**: 80% threshold, HTML/XML reports, source filtering

### conftest.py
- **Shared fixtures**: Database users, clients, temporary directories
- **Mock configurations**: Email, cache, storage, Stripe, Wagtail
- **Django integration**: Ready for Django testing when settings are fixed

## Test Categories

### Markers
- `@pytest.mark.unit` - Unit tests (fast, isolated)
- `@pytest.mark.integration` - Integration tests (slower, with dependencies)  
- `@pytest.mark.slow` - Slow tests (can be skipped for quick feedback)

### Usage Examples

```python
@pytest.mark.unit
def test_basic_function():
    assert True

@pytest.mark.integration
def test_database_integration(regular_user):
    assert regular_user.username == "testuser"

@pytest.mark.slow  
def test_complex_operation():
    # Long-running test
    pass
```

## Available Fixtures

### Basic Fixtures
- `temp_dir` - Temporary directory
- `temp_file` - Temporary file with content

### Django Fixtures (when Django is configured)
- `client` - Django test client
- `admin_user` - Superuser instance
- `regular_user` - Regular user instance
- `staff_user` - Staff user instance
- `authenticated_client` - Client with logged-in user
- `admin_client` - Client with admin user

### Mock Fixtures
- `mock_settings` - Mock Django settings
- `mock_cache` - Mock Django cache
- `mock_email_backend` - Mock email sending
- `mock_storage` - Mock file storage
- `mock_stripe` - Mock Stripe API calls
- `sample_image_data` - Sample PNG image data

## Django Testing

The infrastructure is set up for Django testing, but currently requires fixing dependency compatibility issues in the Django codebase (specifically phonenumber field widgets).

### When Django is working:
```bash
# Set Django settings and run tests
DJANGO_SETTINGS_MODULE=website.settings.test poetry run pytest

# Run Django-specific tests
poetry run pytest tests/test_infrastructure.py
```

### Django Test Settings
- Located at: `rentfree/website/settings/test.py`
- Uses in-memory SQLite database
- Disables migrations for speed
- Includes all necessary test configurations

## Coverage Reporting

### Generating Reports
```bash
# Terminal report
poetry run pytest --cov=rentfree --cov-report=term-missing

# HTML report (opens in browser)
poetry run pytest --cov=rentfree --cov-report=html
open htmlcov/index.html

# XML report (for CI/CD)
poetry run pytest --cov=rentfree --cov-report=xml
```

### Coverage Configuration
- **Source**: `rentfree/` directory
- **Threshold**: 80% minimum coverage
- **Exclusions**: Migrations, settings, test files, virtual environments
- **Reports**: Terminal, HTML, and XML formats

## Development Workflow

### Writing Tests
1. Create test files in appropriate directory (`unit/` or `integration/`)
2. Use descriptive test names: `test_should_do_something_when_condition()`
3. Add appropriate markers (`@pytest.mark.unit`, etc.)
4. Use fixtures for common setup (users, temp directories, etc.)

### Running Tests During Development
```bash
# Quick test run (no coverage)
poetry run pytest --no-cov -v

# Test specific functionality
poetry run pytest tests/unit/test_models.py::test_user_creation -v

# Test with automatic re-run on file changes (install pytest-watch)
poetry add --dev pytest-watch
poetry run ptw
```

## Troubleshooting

### Common Issues

1. **Django settings errors**: Set `DJANGO_SETTINGS_MODULE=website.settings.test`
2. **Import errors**: Ensure `PYTHONPATH` includes project root
3. **Dependency conflicts**: Check Poetry dependencies with `poetry show`
4. **Test discovery**: Ensure test files match patterns in `pyproject.toml`

### Known Issues
- Django app loading currently fails due to phonenumber field widget compatibility
- Some legacy dependencies may need version updates
- Full Django integration pending dependency fixes

### Getting Help
- Run `poetry run pytest --fixtures` to see available fixtures
- Use `poetry run pytest --markers` to see available markers
- Check `pyproject.toml` for current configuration
- Review `tests/conftest.py` for fixture definitions