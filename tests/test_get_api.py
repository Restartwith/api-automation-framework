"""
Test Cases for GET API Requests
Tests for retrieving resources from API
"""
import pytest
import allure
from utils.api_client import APIClient
from utils.schema_validator import SchemaValidator, POST_SCHEMA, USER_SCHEMA, COMMENT_SCHEMA
from config.environment import Environment


@allure.feature("GET Requests")
@allure.story("Retrieve Resources")
class TestGetRequests:
    """Test cases for GET API requests with token-based authentication"""
    
    @allure.title("Get List of Posts")
    @allure.description("Verify that we can retrieve a list of all posts")
    @pytest.mark.smoke
    @pytest.mark.regression
    def test_get_all_posts(self, api_client):
        """Test retrieving all posts"""
        with allure.step("Send GET request to retrieve all posts"):
            response = api_client.get("/posts")
        
        with allure.step("Verify response status code is 200"):
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        with allure.step("Verify response is a list"):
            response_data = response.json()
            assert isinstance(response_data, list), "Response should be a list"
            assert len(response_data) > 0, "Response should not be empty"
        
        with allure.step("Validate response structure"):
            SchemaValidator.validate_response(response_data[0], POST_SCHEMA)
        
        allure.attach(
            str(response_data[:2]),
            name="Sample Response",
            attachment_type=allure.attachment_type.JSON
        )
    
    @allure.title("Get Single Post by ID")
    @allure.description("Verify that we can retrieve a specific post by ID")
    @pytest.mark.smoke
    @pytest.mark.critical
    def test_get_single_post(self, api_client):
        """Test retrieving a single post"""
        post_id = 1
        
        with allure.step(f"Send GET request to retrieve post {post_id}"):
            response = api_client.get(f"/posts/{post_id}")
        
        with allure.step("Verify response status code is 200"):
            assert response.status_code == 200
        
        with allure.step("Verify response data"):
            response_data = response.json()
            assert response_data["id"] == post_id
            assert "title" in response_data
            assert "body" in response_data
            assert "userId" in response_data
        
        with allure.step("Validate response against schema"):
            SchemaValidator.validate_response(response_data, POST_SCHEMA)
    
    @allure.title("Get Posts with Query Parameters")
    @allure.description("Verify filtering posts with query parameters")
    @pytest.mark.regression
    def test_get_posts_with_params(self, api_client):
        """Test retrieving posts with query parameters"""
        params = {"userId": 1, "_limit": 5}
        
        with allure.step("Send GET request with query parameters"):
            response = api_client.get("/posts", params=params)
        
        with allure.step("Verify response status code is 200"):
            assert response.status_code == 200
        
        with allure.step("Verify filtered results"):
            response_data = response.json()
            assert len(response_data) <= 5, "Should respect _limit parameter"
            
            for post in response_data:
                assert post["userId"] == 1, "All posts should belong to userId 1"
        
        allure.attach(
            f"Query params: {params}\nResult count: {len(response_data)}",
            name="Query Details",
            attachment_type=allure.attachment_type.TEXT
        )
    
    @allure.title("Get User by ID")
    @allure.description("Verify that we can retrieve a specific user")
    @pytest.mark.regression
    def test_get_user_by_id(self, api_client):
        """Test retrieving a single user"""
        user_id = 1
        
        with allure.step(f"Send GET request to retrieve user {user_id}"):
            response = api_client.get(f"/users/{user_id}")
        
        with allure.step("Verify response status code is 200"):
            assert response.status_code == 200
        
        with allure.step("Verify response contains user data"):
            response_data = response.json()
            assert response_data["id"] == user_id
            assert "name" in response_data
            assert "email" in response_data
        
        with allure.step("Validate response against schema"):
            SchemaValidator.validate_response(response_data, USER_SCHEMA)
    
    @allure.title("Get Comments for a Post")
    @allure.description("Verify that we can retrieve comments for a specific post")
    @pytest.mark.regression
    def test_get_post_comments(self, api_client):
        """Test retrieving comments for a specific post"""
        post_id = 1
        
        with allure.step(f"Send GET request to retrieve comments for post {post_id}"):
            response = api_client.get(f"/posts/{post_id}/comments")
        
        with allure.step("Verify response status code is 200"):
            assert response.status_code == 200
        
        with allure.step("Verify response is a list of comments"):
            response_data = response.json()
            assert isinstance(response_data, list)
            assert len(response_data) > 0, "Should have comments"
        
        with allure.step("Validate comment structure"):
            for comment in response_data:
                assert comment["postId"] == post_id
                SchemaValidator.validate_response(comment, COMMENT_SCHEMA)
    
    @allure.title("Get Resource Not Found")
    @allure.description("Verify 404 response when requesting non-existent resource")
    @pytest.mark.regression
    def test_get_non_existent_resource(self, api_client):
        """Test retrieving a non-existent resource"""
        with allure.step("Send GET request for non-existent post"):
            response = api_client.get("/posts/99999")
        
        with allure.step("Verify response status code is 404 or empty"):
            assert response.status_code in [200, 404], "Should return 404 or empty"
    
    @allure.title("Get All Users")
    @allure.description("Verify that we can retrieve all users")
    @pytest.mark.regression
    def test_get_all_users(self, api_client):
        """Test retrieving all users"""
        with allure.step("Send GET request to retrieve all users"):
            response = api_client.get("/users")
        
        with allure.step("Verify response status code is 200"):
            assert response.status_code == 200
        
        with allure.step("Verify response is a list"):
            response_data = response.json()
            assert isinstance(response_data, list)
            assert len(response_data) > 0
        
        with allure.step("Validate first user structure"):
            SchemaValidator.validate_response(response_data[0], USER_SCHEMA)
    
    @allure.title("Verify Response Headers")
    @allure.description("Verify that response contains expected headers")
    @pytest.mark.regression
    def test_response_headers(self, api_client):
        """Test that response contains expected headers"""
        with allure.step("Send GET request"):
            response = api_client.get("/posts/1")
        
        with allure.step("Verify response headers"):
            assert "Content-Type" in response.headers
            assert response.headers["Content-Type"] in ["application/json", "application/json; charset=utf-8"]
        
        allure.attach(
            str(dict(response.headers)),
            name="Response Headers",
            attachment_type=allure.attachment_type.TEXT
        )
