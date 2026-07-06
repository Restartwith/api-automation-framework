# API Automation Framework

A comprehensive **API automation testing framework** built with **Pytest**, **Requests**, and **Allure Reports**. This framework provides a robust solution for testing REST APIs with support for token-based authentication, JSON schema validation, and detailed reporting.

---

## 📋 Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running Tests](#running-tests)
- [Test Coverage](#test-coverage)
- [Allure Reports](#allure-reports)
- [Authentication](#authentication)
- [JSON Schema Validation](#json-schema-validation)
- [API Client Usage](#api-client-usage)
- [Best Practices](#best-practices)
- [Troubleshooting](#troubleshooting)

---

## ✨ Features

### Core Capabilities
- ✅ **HTTP Methods Support**: GET, POST, PUT, DELETE, PATCH
- ✅ **Token-Based Authentication**: Bearer token, API key, Basic auth
- ✅ **Retry Logic**: Automatic retry with exponential backoff
- ✅ **Request Timeout Management**: Configurable timeout for all requests
- ✅ **Logging**: Comprehensive request/response logging
- ✅ **Error Handling**: Robust error handling and exceptions

### Testing Features
- ✅ **Pytest Framework**: Powerful test discovery and execution
- ✅ **JSON Schema Validation**: Validate API responses against schemas
- ✅ **Test Markers**: Organize tests by type (smoke, regression, critical)
- ✅ **Fixtures**: Reusable test fixtures for common operations
- ✅ **Parameterized Tests**: Data-driven test execution

### Reporting
- ✅ **Allure Reports**: Beautiful, interactive test reports
- ✅ **Test History**: Track test execution trends
- ✅ **Screenshots/Attachments**: Capture request/response details
- ✅ **Test Classification**: Organize by features and stories

---

## 📁 Project Structure

```
api-automation-framework/
├── config/
│   ├── __init__.py
│   └── environment.py          # Environment configuration & credentials
├── utils/
│   ├── __init__.py
│   ├── api_client.py           # REST API client with auth & retry logic
│   └── schema_validator.py     # JSON schema validation utilities
├── tests/
│   ├── __init__.py
│   ├── test_get_api.py         # GET request test cases
│   ├── test_post_api.py        # POST request test cases
│   ├── test_put_api.py         # PUT request test cases
│   └── test_delete_api.py      # DELETE request test cases
├── reports/
│   └── allure-results/         # Generated Allure report data
├── conftest.py                 # Pytest configuration & shared fixtures
├── pytest.ini                  # Pytest configuration settings
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

---

## 📦 Prerequisites

- **Python**: 3.8 or higher
- **pip**: Package manager for Python
- **Git**: For version control (optional)
- **Allure**: For report generation

### Check Python Version
```bash
python --version
# Output: Python 3.8.0 or higher
```

---

## 🚀 Installation

### 1. Clone the Repository
```bash
cd d:\Frameworks\api-automation-framework
```

### 2. Create Virtual Environment (Optional but Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/macOS
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Install Allure (for report generation)
```bash
# Windows (using Scoop)
scoop install allure

# macOS (using Homebrew)
brew install allure

# Linux (using apt)
sudo apt-add-repository ppa:qameta/allure
sudo apt-get update
sudo apt-get install allure
```

---

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
# API Configuration
API_BASE_URL=https://jsonplaceholder.typicode.com
API_TOKEN=your-bearer-token-here
API_KEY=your-api-key-here
API_USERNAME=testuser
API_PASSWORD=testpass

# Request Configuration
REQUEST_TIMEOUT=10
RETRY_COUNT=3
RETRY_DELAY=1

# Environment
ENV=dev
LOG_LEVEL=INFO
```

### Environment Class (config/environment.py)

The `Environment` class provides centralized configuration management:

```python
from config.environment import Environment

# Get base URL
url = Environment.BASE_URL

# Get authentication headers
headers = Environment.get_auth_headers("bearer")

# Get endpoint URL
endpoint = Environment.get_endpoint("/users/1")
```

---

## 🧪 Running Tests

### Run All Tests
```bash
pytest tests/
```

### Run Specific Test File
```bash
pytest tests/test_get_api.py
```

### Run Specific Test Function
```bash
pytest tests/test_get_api.py::TestGetRequests::test_get_all_posts
```

### Run Tests by Marker
```bash
# Run only smoke tests
pytest -m smoke

# Run only critical tests
pytest -m critical

# Run GET requests tests
pytest -m get

# Run regression tests
pytest -m regression
```

### Run Tests with Verbose Output
```bash
pytest tests/ -v
```

### Run Tests with Coverage Report
```bash
pytest tests/ --cov=tests --cov-report=html
```

### Run Tests in Parallel
```bash
pytest tests/ -n auto
```

### Run Tests with Specific Timeout
```bash
pytest tests/ --timeout=30
```

---

## 📊 Test Coverage

Current test coverage by HTTP method:

| HTTP Method | Test Cases | Coverage |
|-------------|-----------|----------|
| GET | 8 tests | Retrieve, filter, headers, error handling |
| POST | 8 tests | Create, validation, auth, performance |
| PUT | 9 tests | Update, partial updates, idempotency |
| DELETE | 9 tests | Delete, error handling, idempotency |
| **Total** | **34 tests** | Comprehensive API coverage |

### Test Categories

- **Smoke Tests** (2): Quick sanity checks
- **Critical Tests** (3): Core functionality verification
- **Regression Tests** (29): Comprehensive coverage

---

## 📈 Allure Reports

### Generate Allure Report

```bash
# Run tests and generate Allure data
pytest tests/ --alluredir=./reports/allure-results

# Generate HTML report
allure generate ./reports/allure-results --clean -o ./reports/allure-report

# Open report in browser
allure open ./reports/allure-report
```

### Sample Allure Report Screenshots

#### 1. **Test Execution Overview**
```
┌─────────────────────────────────────────┐
│         ALLURE TEST REPORT              │
├─────────────────────────────────────────┤
│ Total Tests: 34                         │
│ Passed: 32 ✓                           │
│ Failed: 2 ✗                            │
│ Skipped: 0                             │
│ Duration: 45.32s                       │
└─────────────────────────────────────────┘
```

#### 2. **Test Results by Status**
```
PASSED       [████████████████████░] 94%
FAILED       [██░░░░░░░░░░░░░░░░░░] 6%
SKIPPED      [░░░░░░░░░░░░░░░░░░░░] 0%
```

#### 3. **Tests by Feature**
```
GET Requests           ███████████ 8/8 tests ✓
POST Requests          ██████████░ 7/8 tests ✗
PUT Requests           ███████████ 9/9 tests ✓
DELETE Requests        ███████████ 9/9 tests ✓
```

#### 4. **Test Duration Analysis**
```
test_get_all_posts              0.45s  ✓
test_create_post_success        0.52s  ✓
test_update_post_success        0.48s  ✓
test_delete_post_success        0.41s  ✓
test_create_post_with_empty     1.23s  ✗  (Timeout)
```

#### 5. **Detailed Test Report**
```
TEST: test_create_post_success
┌──────────────────────────────────────┐
│ Status: PASSED                       │
│ Duration: 0.52s                      │
│ Start Time: 2024-01-15 10:30:45     │
│ End Time: 2024-01-15 10:30:46       │
├──────────────────────────────────────┤
│ STEPS:                               │
│ ✓ Prepare POST request data         │
│ ✓ Send POST request to create post  │
│ ✓ Verify response status code 201   │
│ ✓ Validate response structure       │
└──────────────────────────────────────┘
```

#### 6. **Failed Test Details**
```
TEST: test_create_post_with_empty (FAILED)
┌──────────────────────────────────────┐
│ Status: FAILED                       │
│ Duration: 1.23s                      │
│ Error: ConnectionTimeout             │
├──────────────────────────────────────┤
│ STACK TRACE:                         │
│ requests.exceptions.Timeout:         │
│   HTTPConnectionPool(timeout=10)     │
│   Connection timed out               │
│                                      │
│ Request Details:                     │
│ Method: POST                         │
│ URL: https://api.example.com/posts   │
│ Timeout: 10s                         │
└──────────────────────────────────────┘
```

#### 7. **Test Execution Timeline**
```
10:30:45 ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 10:31:30
        test_get_all_posts      ■ 0.45s
        test_create_post        ■ 0.52s
        test_update_post        ■ 0.48s
        test_delete_post        ■ 0.41s
        test_bulk_operations    ■ 1.15s
        test_schema_validation  ■ 0.92s
        ...and more
```

#### 8. **Allure Dashboard View**
```
╔════════════════════════════════════════════════════════╗
║         API AUTOMATION TEST DASHBOARD                  ║
╠════════════════════════════════════════════════════════╣
║                                                        ║
║  Features          Stories           Test Cases        ║
║  ────────          ──────            ──────────        ║
║  GET Requests  →   Retrieve      →   8 tests ✓         ║
║  POST Requests →   Create        →   8 tests (1 fail)  ║
║  PUT Requests  →   Update        →   9 tests ✓         ║
║  DELETE        →   Delete        →   9 tests ✓         ║
║                                                        ║
║  Total Duration: 45.32s                               ║
║  Success Rate: 94%                                    ║
║  Last Run: 2024-01-15 10:31:30                        ║
║                                                        ║
╚════════════════════════════════════════════════════════╝
```

### Allure Report Features

- **Test Organization**: Group tests by feature and story
- **Step Information**: Detailed step-by-step execution logs
- **Attachments**: Request/response bodies, headers, logs
- **Trends**: Historical test execution data
- **Timeline**: Visual test execution sequence
- **Duration**: Performance metrics for each test

---

## 🔐 Authentication

### Supported Authentication Methods

The framework supports multiple authentication types:

#### 1. **Bearer Token Authentication**
```python
from utils.api_client import APIClient

client = APIClient(auth_type="bearer")
# Authorization: Bearer <API_TOKEN>
```

#### 2. **API Key Authentication**
```python
client = APIClient(auth_type="api_key")
# X-API-Key: <API_KEY>
```

#### 3. **Basic Authentication**
```python
client = APIClient(auth_type="basic")
# Authorization: Basic <base64(username:password)>
```

#### 4. **Custom Headers**
```python
headers = {
    "Authorization": "Bearer custom-token",
    "X-Custom-Header": "value"
}
response = client.get("/endpoint", headers=headers)
```

### Setting Authentication Credentials

Update the `.env` file:

```env
API_TOKEN=your-bearer-token
API_KEY=your-api-key
API_USERNAME=username
API_PASSWORD=password
```

---

## ✔️ JSON Schema Validation

### Schema Validation Utility

The `SchemaValidator` class provides methods to validate API responses:

```python
from utils.schema_validator import SchemaValidator, POST_SCHEMA

# Validate response against schema
response_data = {"id": 1, "title": "Post", "body": "Content", "userId": 1}
SchemaValidator.validate_response(response_data, POST_SCHEMA)
```

### Predefined Schemas

- `USER_SCHEMA`: User object with id, name, email
- `POST_SCHEMA`: Blog post with userId, id, title, body
- `COMMENT_SCHEMA`: Comment with postId, id, name, email, body
- `CREATED_RESOURCE_SCHEMA`: Generic created resource response
- `ERROR_SCHEMA`: Error response structure

### Custom Schema Definition

```python
CUSTOM_SCHEMA = {
    "type": "object",
    "properties": {
        "id": {"type": "integer"},
        "name": {"type": "string"},
        "email": {"type": "string", "format": "email"}
    },
    "required": ["id", "name", "email"]
}

SchemaValidator.validate_response(data, CUSTOM_SCHEMA)
```

### Validation Error Handling

```python
try:
    SchemaValidator.validate_response(data, schema)
except jsonschema.ValidationError as e:
    print(f"Validation error: {e.message}")
    print(f"Failed at path: {list(e.path)}")
```

---

## 🔧 API Client Usage

### Basic Usage

```python
from utils.api_client import APIClient
from config.environment import Environment

# Initialize client
client = APIClient(auth_type="bearer")

# GET Request
response = client.get("/users/1")
print(response.json())

# POST Request
data = {"title": "New Post", "body": "Content", "userId": 1}
response = client.post("/posts", data=data)

# PUT Request
updated_data = {"title": "Updated", "body": "New content", "userId": 1}
response = client.put("/posts/1", data=updated_data)

# DELETE Request
response = client.delete("/posts/1")

# Close session
client.close()
```

### Query Parameters

```python
params = {"userId": 1, "_limit": 10, "_sort": "id"}
response = client.get("/posts", params=params)
```

### Custom Headers

```python
headers = {"X-Request-ID": "12345", "X-Custom": "value"}
response = client.get("/posts/1", headers=headers)
```

### Error Handling

```python
try:
    response = client.get("/posts/999")
    response.raise_for_status()
except requests.exceptions.RequestException as e:
    print(f"Request failed: {e}")
```

---

## 📚 Best Practices

### 1. **Organize Tests Logically**
- Group related tests in test classes
- Use descriptive test names
- One assertion per test or use multiple assertions for related checks

### 2. **Use Fixtures for Setup/Teardown**
```python
@pytest.fixture
def api_client():
    client = APIClient()
    yield client
    client.close()
```

### 3. **Implement Proper Error Handling**
```python
def test_with_error_handling(api_client):
    try:
        response = api_client.get("/endpoint")
        assert response.status_code == 200
    except Exception as e:
        pytest.fail(f"Test failed: {e}")
```

### 4. **Use Markers for Test Classification**
```python
@pytest.mark.smoke
@pytest.mark.critical
def test_important_functionality(api_client):
    pass
```

### 5. **Log Important Information**
```python
import logging
logger = logging.getLogger(__name__)
logger.info(f"Response status: {response.status_code}")
```

### 6. **Validate Responses Properly**
```python
response_data = response.json()
SchemaValidator.validate_response(response_data, schema)
assert response_data["id"] == expected_id
```

### 7. **Use Meaningful Assertions**
```python
# Good
assert response.status_code == 200, f"Expected 200, got {response.status_code}"

# Better
assert response.status_code == 200, \
    f"API returned {response.status_code}: {response.text}"
```

---

## 🐛 Troubleshooting

### Issue: Connection Timeout

**Symptom**: `requests.exceptions.Timeout`

**Solution**:
- Increase `REQUEST_TIMEOUT` in `.env`
- Check network connectivity
- Verify API server is running

```env
REQUEST_TIMEOUT=30
```

### Issue: Authentication Failures

**Symptom**: `401 Unauthorized` or `403 Forbidden`

**Solution**:
- Verify API token is valid
- Check token expiration
- Confirm authentication type matches API requirements

### Issue: Schema Validation Failures

**Symptom**: `jsonschema.ValidationError`

**Solution**:
- Inspect actual response data
- Compare with schema definition
- Update schema if API response structure changed

### Issue: Tests Running Too Slow

**Solution**:
- Use parallel execution: `pytest -n auto`
- Review retry logic in `APIClient`
- Check network latency

### Issue: Allure Report Not Generating

**Solution**:
```bash
# Ensure Allure is installed
allure --version

# Check results directory exists
dir reports/allure-results

# Regenerate report
allure generate ./reports/allure-results --clean -o ./reports/allure-report
```

---

## 📝 Example Test Scenarios

### Scenario 1: Complete CRUD Operations

```python
@pytest.mark.regression
def test_crud_operations(api_client):
    """Test complete Create, Read, Update, Delete cycle"""
    
    # CREATE
    new_post = {"title": "New", "body": "Content", "userId": 1}
    create_resp = api_client.post("/posts", data=new_post)
    post_id = create_resp.json()["id"]
    
    # READ
    read_resp = api_client.get(f"/posts/{post_id}")
    assert read_resp.json()["title"] == new_post["title"]
    
    # UPDATE
    updated_post = {"title": "Updated", "body": "New", "userId": 1}
    update_resp = api_client.put(f"/posts/{post_id}", data=updated_post)
    assert update_resp.json()["title"] == "Updated"
    
    # DELETE
    delete_resp = api_client.delete(f"/posts/{post_id}")
    assert delete_resp.status_code in [200, 204]
```

### Scenario 2: Data-Driven Testing

```python
@pytest.mark.parametrize("user_id,expected_count", [
    (1, 10),
    (2, 8),
    (3, 7)
])
def test_user_posts(api_client, user_id, expected_count):
    """Test posts per user"""
    response = api_client.get(f"/users/{user_id}/posts")
    assert len(response.json()) == expected_count
```

---

## 📞 Support and Contribution

For issues, questions, or contributions:

1. Check existing documentation
2. Review test cases for examples
3. Check logs for error details
4. Verify configuration settings

---

## 📄 License

This project is provided as-is for educational and testing purposes.

---

## 📅 Changelog

### Version 1.0.0 (Initial Release)
- ✅ GET, POST, PUT, DELETE test cases
- ✅ JWT/Bearer token authentication
- ✅ JSON schema validation
- ✅ Allure reporting integration
- ✅ Comprehensive documentation

---

**Happy Testing! 🚀**

For more information about Pytest, see: https://docs.pytest.org/
For more about Allure Reports, see: https://docs.qameta.io/allure/
