"""
Django test settings for website project.

This module provides test-specific settings that override base settings
to ensure fast and isolated testing.
"""

# Override environment variables for testing BEFORE importing base
import os
os.environ.setdefault('DOSITE_NAME', 'Test Site')
os.environ.setdefault('DOTIME_ZONES', 'America/New_York')
os.environ.setdefault('DOEMAIL_ADDR', 'test@example.com')
os.environ.setdefault('DOEMAIL_USER', 'testuser')
os.environ.setdefault('DOEMAIL_PASS', 'testpass')
os.environ.setdefault('DOEMAIL_ADMIN', 'Test Admin')
os.environ.setdefault('DOSECRET_KEY', 'test-secret-key')
os.environ.setdefault('DOSTRIPE_TESTPUB', 'pk_test_test')
os.environ.setdefault('DOSTRIPE_TESTKEY', 'sk_test_test')
os.environ.setdefault('DOSTRIPE_WHKEY', 'whsec_test')

from .base import *
import tempfile
from pathlib import Path

# Fix BASE_DIR path issue for testing
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# Test-specific settings
TESTING = True

# Required Django settings
SECRET_KEY = 'test-secret-key-not-for-production-use-only-in-testing'

# Email settings for testing
EMAIL_ADMIN = 'Test Admin'
EMAIL_ADDR = 'test@example.com'
DEFAULT_FROM_EMAIL = 'Test Admin <test@example.com>'
SERVER_EMAIL = 'test@example.com'
MANAGERS = 'Test Admin'

# Use in-memory SQLite database for fast testing
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': ':memory:',
    }
}

# Disable caching during tests
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.dummy.DummyCache',
    }
}

# Use console email backend for testing
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

# Use temporary directory for file storage
DEFAULT_FILE_STORAGE = 'django.core.files.storage.FileSystemStorage'

# Disable migrations for faster testing
class DisableMigrations:
    def __contains__(self, item):
        return True
    
    def __getitem__(self, item):
        return None

MIGRATION_MODULES = DisableMigrations()

# Use temporary directory for media files
MEDIA_ROOT = tempfile.mkdtemp()

# Use temporary directory for static files
STATIC_ROOT = tempfile.mkdtemp()

# Disable debug during testing
DEBUG = False

# Use a simple password hasher for faster testing
PASSWORD_HASHERS = [
    'django.contrib.auth.hashers.MD5PasswordHasher',
]

# Disable logging during tests to avoid cluttering output
LOGGING_CONFIG = None
import logging
logging.disable(logging.CRITICAL)

# Test-specific Wagtail settings
WAGTAIL_SITE_NAME = 'Test Site'
WAGTAIL_USER_TIME_ZONES = ['America/New_York']

# Environment variables already set above

# Disable external services during testing
ANYMAIL = {
    "AMAZON_SES_CLIENT_PARAMS": {
        "aws_access_key_id": "test",
        "aws_secret_access_key": "test",
        "region_name": "us-east-1",
    },
}

# Test-specific Stripe settings
STRIPE_PUBLISHABLE_KEY = "pk_test_test"
STRIPE_SECRET_KEY = "sk_test_test"
DJSTRIPE_WEBHOOK_SECRET = "test_secret"
DJSTRIPE_USE_NATIVE_JSONFIELD = True

# Disable wagtail cache for testing
WAGTAIL_CACHE = False

# Simplify comment settings for testing
COMMENT_FROM_EMAIL = 'test@example.com'

# Allow all hosts in testing
ALLOWED_HOSTS = ['*']

# Ensure CSRF is disabled for testing
CSRF_COOKIE_SECURE = False
SESSION_COOKIE_SECURE = False

# Django test runner
TEST_RUNNER = 'django.test.runner.DiscoverRunner'

# Wagtail media settings for testing
WAGTAILMEDIA = {
    "MEDIA_MODEL": 'website.CustomMedia',
    "MEDIA_FORM_BASE": 'website.mediaform.BaseMediaForm',
    "AUDIO_EXTENSIONS": [],
    "VIDEO_EXTENSIONS": [],
}

# Middleware configuration for testing
MIDDLEWARE = [
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'allauth.account.middleware.AccountMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'wagtail.contrib.redirects.middleware.RedirectMiddleware',
]

# Authentication backends
AUTHENTICATION_BACKENDS = (
    'django.contrib.auth.backends.ModelBackend',
    'allauth.account.auth_backends.AuthenticationBackend',
)