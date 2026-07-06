"""
Pytest configuration file with fixtures and hooks
Provides common fixtures for API testing
"""
import pytest
import logging
from utils.api_client import APIClient
from config.environment import Environment

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


@pytest.fixture(scope="session")
def api_client():
    """
    Session-scoped fixture for API client
    Provides a single API client instance for all tests
    """
    client = APIClient(auth_type="bearer")
    logger.info(f"Initializing API Client for {Environment.ENV_NAME} environment")
    logger.info(f"Base URL: {Environment.BASE_URL}")
    
    yield client
    
    # Cleanup
    client.close()
    logger.info("API Client session closed")


@pytest.fixture(scope="function")
def api_client_function():
    """
    Function-scoped fixture for API client
    Creates a new client for each test
    """
    client = APIClient(auth_type="bearer")
    yield client
    client.close()


@pytest.fixture
def auth_headers():
    """Provide authentication headers"""
    return Environment.get_auth_headers("bearer")


@pytest.fixture
def api_key_headers():
    """Provide API key authentication headers"""
    return Environment.get_auth_headers("api_key")


@pytest.fixture
def sample_post_data():
    """Sample data for POST requests"""
    return {
        "title": "Test Post",
        "body": "This is a test post for API automation",
        "userId": 1
    }


@pytest.fixture
def sample_update_data():
    """Sample data for PUT/PATCH requests"""
    return {
        "title": "Updated Post",
        "body": "This post has been updated",
        "userId": 1
    }


@pytest.fixture(autouse=True)
def log_test_info(request):
    """
    Automatically log test information
    This fixture runs for every test
    """
    logger.info(f"{'='*60}")
    logger.info(f"Starting Test: {request.node.name}")
    logger.info(f"{'='*60}")
    
    yield
    
    logger.info(f"Test Completed: {request.node.name}")


@pytest.fixture
def retry_on_failure():
    """
    Retry mechanism for unstable tests
    Usage: assert_with_retry(condition, retries=3)
    """
    def retry_assert(condition, retries=3, delay=1):
        import time
        for attempt in range(retries):
            try:
                assert condition, f"Assertion failed on attempt {attempt + 1}"
                return True
            except AssertionError as e:
                if attempt < retries - 1:
                    logger.warning(f"Assertion failed, retrying in {delay}s...")
                    time.sleep(delay)
                else:
                    raise e
        return False
    
    return retry_assert


def pytest_configure(config):
    """Register custom markers"""
    config.addinivalue_line(
        "markers", "smoke: mark test as a smoke test"
    )
    config.addinivalue_line(
        "markers", "regression: mark test as a regression test"
    )
    config.addinivalue_line(
        "markers", "critical: mark test as a critical test"
    )
    config.addinivalue_line(
        "markers", "integration: mark test as an integration test"
    )


def pytest_collection_modifyitems(config, items):
    """Modify test collection"""
    for item in items:
        # Add markers based on test file names
        if "test_get" in item.nodeid:
            item.add_marker(pytest.mark.get)
        if "test_post" in item.nodeid:
            item.add_marker(pytest.mark.post)
        if "test_put" in item.nodeid:
            item.add_marker(pytest.mark.put)
        if "test_delete" in item.nodeid:
            item.add_marker(pytest.mark.delete)
