"""
Test Cases for POST API Requests
Tests for creating resources via API with authentication
"""
import pytest
import allure
from utils.api_client import APIClient
from utils.schema_validator import SchemaValidator, CREATED_RESOURCE_SCHEMA
from config.environment import Environment


@allure.feature("POST Requests")
@allure.story("Create Resources")
class TestPostRequests:
    """Test cases for POST API requests with token-based authentication"""
    
    @allure.title("Create a New Post")
    @allure.description("Verify that we can create a new post via POST request")
    @pytest.mark.smoke
    @pytest.mark.critical
    def test_create_post_success(self, api_client, sample_post_data):
        """Test creating a new post"""
        with allure.step("Prepare POST request data"):
            data = sample_post_data
            allure.attach(
                str(data),
                name="Request Body",
                attachment_type=allure.attachment_type.JSON
            )
        
        with allure.step("Send POST request to create post"):
            response = api_client.post("/posts", data=data)
        
        with allure.step("Verify response status code is 201"):
            assert response.status_code == 201, f"Expected 201, got {response.status_code}"
        
        with allure.step("Verify response contains created resource"):
            response_data = response.json()
            assert "id" in response_data, "Response should contain id"
            assert response_data["title"] == data["title"]
            assert response_data["body"] == data["body"]
            assert response_data["userId"] == data["userId"]
        
        with allure.step("Validate response structure"):
            SchemaValidator.validate_response(response_data, CREATED_RESOURCE_SCHEMA)
        
        allure.attach(
            str(response_data),
            name="Response Body",
            attachment_type=allure.attachment_type.JSON
        )
    
    @allure.title("Create Post with Invalid Data")
    @allure.description("Verify handling of POST request with missing required fields")
    @pytest.mark.regression
    def test_create_post_with_missing_fields(self, api_client):
        """Test creating a post with missing required fields"""
        invalid_data = {
            "title": "Incomplete Post"
            # Missing 'body' and 'userId'
        }
        
        with allure.step("Send POST request with incomplete data"):
            response = api_client.post("/posts", data=invalid_data)
        
        with allure.step("Verify response status code"):
            # Note: JSONPlaceholder accepts any data, so we verify the response is valid
            assert response.status_code in [200, 201], f"Got {response.status_code}"
        
        allure.attach(
            str(response.json()),
            name="Response to Invalid Data",
            attachment_type=allure.attachment_type.JSON
        )
    
    @allure.title("Create Post with Custom Headers")
    @allure.description("Verify POST request with custom authentication headers")
    @pytest.mark.regression
    def test_create_post_with_custom_headers(self, api_client, sample_post_data, auth_headers):
        """Test creating a post with custom authentication headers"""
        with allure.step("Prepare data and custom headers"):
            data = sample_post_data
            custom_headers = {**auth_headers, "X-Request-ID": "test-req-123"}
        
        with allure.step("Send POST request with custom headers"):
            response = api_client.post(
                "/posts",
                data=data,
                headers=custom_headers
            )
        
        with allure.step("Verify request succeeded"):
            assert response.status_code in [200, 201]
        
        allure.attach(
            f"Custom header: X-Request-ID = test-req-123\nStatus: {response.status_code}",
            name="Request Details",
            attachment_type=allure.attachment_type.TEXT
        )
    
    @allure.title("Create Multiple Posts")
    @allure.description("Verify creating multiple resources in sequence")
    @pytest.mark.regression
    def test_create_multiple_posts(self, api_client):
        """Test creating multiple posts"""
        posts_data = [
            {"title": "First Post", "body": "Content 1", "userId": 1},
            {"title": "Second Post", "body": "Content 2", "userId": 1},
            {"title": "Third Post", "body": "Content 3", "userId": 2},
        ]
        
        created_ids = []
        
        for idx, post_data in enumerate(posts_data, 1):
            with allure.step(f"Create post {idx}"):
                response = api_client.post("/posts", data=post_data)
                assert response.status_code in [200, 201]
                created_ids.append(response.json()["id"])
        
        with allure.step("Verify all posts were created"):
            assert len(created_ids) == len(posts_data)
        
        allure.attach(
            str(created_ids),
            name="Created Post IDs",
            attachment_type=allure.attachment_type.TEXT
        )
    
    @allure.title("Create Post and Verify Persistence")
    @allure.description("Verify that created resource can be retrieved")
    @pytest.mark.critical
    def test_create_post_and_verify(self, api_client, sample_post_data):
        """Test creating a post and then retrieving it"""
        with allure.step("Create new post"):
            response = api_client.post("/posts", data=sample_post_data)
            assert response.status_code in [200, 201]
            created_post = response.json()
            post_id = created_post["id"]
        
        with allure.step(f"Retrieve created post with ID {post_id}"):
            get_response = api_client.get(f"/posts/{post_id}")
        
        with allure.step("Verify retrieved post matches created post"):
            if get_response.status_code == 200:
                retrieved_post = get_response.json()
                assert retrieved_post["title"] == sample_post_data["title"]
        
        allure.attach(
            f"Created ID: {post_id}\nStatus: {get_response.status_code}",
            name="Verification Result",
            attachment_type=allure.attachment_type.TEXT
        )
    
    @allure.title("Create Post with Empty Body")
    @allure.description("Verify handling of POST with empty string body")
    @pytest.mark.regression
    def test_create_post_with_empty_body(self, api_client):
        """Test creating a post with empty body"""
        data = {
            "title": "Post with Empty Body",
            "body": "",
            "userId": 1
        }
        
        with allure.step("Send POST request with empty body"):
            response = api_client.post("/posts", data=data)
        
        with allure.step("Verify response status"):
            assert response.status_code in [200, 201]
    
    @allure.title("Create Post with Large Payload")
    @allure.description("Verify POST request with large data payload")
    @pytest.mark.regression
    def test_create_post_with_large_payload(self, api_client):
        """Test creating a post with large content"""
        large_body = "Lorem ipsum dolor sit amet. " * 100
        data = {
            "title": "Post with Large Content",
            "body": large_body,
            "userId": 1
        }
        
        with allure.step("Send POST request with large payload"):
            response = api_client.post("/posts", data=data)
        
        with allure.step("Verify request succeeded"):
            assert response.status_code in [200, 201]
        
        allure.attach(
            f"Payload size: {len(large_body)} characters",
            name="Payload Info",
            attachment_type=allure.attachment_type.TEXT
        )
    
    @allure.title("Create Post Response Time")
    @allure.description("Verify POST request response time is within acceptable range")
    @pytest.mark.regression
    def test_create_post_response_time(self, api_client, sample_post_data):
        """Test that POST response is received within acceptable time"""
        import time
        
        with allure.step("Send POST request and measure response time"):
            start_time = time.time()
            response = api_client.post("/posts", data=sample_post_data)
            response_time = time.time() - start_time
        
        with allure.step(f"Verify response time ({response_time:.3f}s) is acceptable"):
            assert response_time < 10, f"Response took {response_time}s, expected < 10s"
        
        allure.attach(
            f"Response Time: {response_time:.3f} seconds",
            name="Performance Metrics",
            attachment_type=allure.attachment_type.TEXT
        )
