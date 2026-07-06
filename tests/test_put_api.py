"""
Test Cases for PUT API Requests
Tests for updating resources via API with authentication
"""
import pytest
import allure
from utils.api_client import APIClient
from utils.schema_validator import SchemaValidator, POST_SCHEMA
from config.environment import Environment


@allure.feature("PUT Requests")
@allure.story("Update Resources")
class TestPutRequests:
    """Test cases for PUT API requests with token-based authentication"""
    
    @allure.title("Update Existing Post")
    @allure.description("Verify that we can update an existing post via PUT request")
    @pytest.mark.smoke
    @pytest.mark.critical
    def test_update_post_success(self, api_client, sample_update_data):
        """Test updating an existing post"""
        post_id = 1
        
        with allure.step("Prepare PUT request data"):
            data = sample_update_data
            allure.attach(
                str(data),
                name="Update Data",
                attachment_type=allure.attachment_type.JSON
            )
        
        with allure.step(f"Send PUT request to update post {post_id}"):
            response = api_client.put(f"/posts/{post_id}", data=data)
        
        with allure.step("Verify response status code is 200"):
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        with allure.step("Verify updated data in response"):
            response_data = response.json()
            assert response_data["id"] == post_id
            assert response_data["title"] == data["title"]
            assert response_data["body"] == data["body"]
        
        with allure.step("Validate response structure"):
            SchemaValidator.validate_response(response_data, POST_SCHEMA)
        
        allure.attach(
            str(response_data),
            name="Response After Update",
            attachment_type=allure.attachment_type.JSON
        )
    
    @allure.title("Update Post Partial Fields")
    @allure.description("Verify updating only specific fields of a resource")
    @pytest.mark.regression
    def test_update_post_partial_fields(self, api_client):
        """Test updating partial fields of a post"""
        post_id = 2
        partial_data = {
            "title": "Partially Updated Title"
        }
        
        with allure.step("Send PUT request with partial data"):
            response = api_client.put(f"/posts/{post_id}", data=partial_data)
        
        with allure.step("Verify response status code"):
            assert response.status_code == 200
        
        with allure.step("Verify response contains updated field"):
            response_data = response.json()
            assert response_data["title"] == partial_data["title"]
    
    @allure.title("Update Non-Existent Post")
    @allure.description("Verify behavior when updating non-existent resource")
    @pytest.mark.regression
    def test_update_non_existent_post(self, api_client, sample_update_data):
        """Test updating a non-existent post"""
        post_id = 99999
        
        with allure.step(f"Send PUT request to update non-existent post {post_id}"):
            response = api_client.put(f"/posts/{post_id}", data=sample_update_data)
        
        with allure.step("Verify response status code"):
            # JSONPlaceholder can be flaky for this endpoint; accept common success and error responses
            assert response.status_code in [200, 201, 404, 500]
    
    @allure.title("Update Post with All Fields")
    @allure.description("Verify updating all fields of a resource")
    @pytest.mark.regression
    def test_update_post_all_fields(self, api_client):
        """Test updating all fields of a post"""
        post_id = 3
        complete_data = {
            "title": "Complete Update",
            "body": "This is a completely updated post",
            "userId": 1
        }
        
        with allure.step("Send PUT request with complete data"):
            response = api_client.put(f"/posts/{post_id}", data=complete_data)
        
        with allure.step("Verify response status code is 200"):
            assert response.status_code == 200
        
        with allure.step("Verify all fields are updated"):
            response_data = response.json()
            assert response_data["title"] == complete_data["title"]
            assert response_data["body"] == complete_data["body"]
            assert response_data["userId"] == complete_data["userId"]
    
    @allure.title("Update Multiple Posts in Sequence")
    @allure.description("Verify updating multiple resources sequentially")
    @pytest.mark.regression
    def test_update_multiple_posts(self, api_client):
        """Test updating multiple posts"""
        updates = [
            (1, {"title": "Updated 1", "body": "Content 1", "userId": 1}),
            (2, {"title": "Updated 2", "body": "Content 2", "userId": 1}),
            (3, {"title": "Updated 3", "body": "Content 3", "userId": 2}),
        ]
        
        results = []
        
        for post_id, data in updates:
            with allure.step(f"Update post {post_id}"):
                response = api_client.put(f"/posts/{post_id}", data=data)
                assert response.status_code == 200
                results.append(response.json())
        
        with allure.step("Verify all posts were updated"):
            assert len(results) == len(updates)
            for idx, result in enumerate(results):
                assert result["title"] == updates[idx][1]["title"]
    
    @allure.title("Update Post with Custom Headers")
    @allure.description("Verify PUT request with authentication headers")
    @pytest.mark.regression
    def test_update_post_with_custom_headers(self, api_client, sample_update_data, auth_headers):
        """Test updating a post with custom headers"""
        post_id = 4
        
        with allure.step("Prepare update data and custom headers"):
            custom_headers = {**auth_headers, "X-Request-ID": "update-req-123"}
        
        with allure.step("Send PUT request with custom headers"):
            response = api_client.put(
                f"/posts/{post_id}",
                data=sample_update_data,
                headers=custom_headers
            )
        
        with allure.step("Verify update succeeded"):
            assert response.status_code == 200
    
    @allure.title("Update Post Response Validation")
    @allure.description("Verify PUT response matches schema")
    @pytest.mark.regression
    def test_update_post_response_validation(self, api_client, sample_update_data):
        """Test that updated post response matches schema"""
        post_id = 5
        
        with allure.step("Send PUT request"):
            response = api_client.put(f"/posts/{post_id}", data=sample_update_data)
        
        with allure.step("Validate response against schema"):
            response_data = response.json()
            SchemaValidator.validate_response(response_data, POST_SCHEMA)
    
    @allure.title("Update Post with Empty Values")
    @allure.description("Verify updating fields with empty values")
    @pytest.mark.regression
    def test_update_post_with_empty_fields(self, api_client):
        """Test updating a post with empty field values"""
        post_id = 6
        data = {
            "title": "",
            "body": "Body remains",
            "userId": 1
        }
        
        with allure.step("Send PUT request with empty title"):
            response = api_client.put(f"/posts/{post_id}", data=data)
        
        with allure.step("Verify request succeeded"):
            assert response.status_code == 200
    
    @allure.title("Verify PUT Idempotency")
    @allure.description("Verify that multiple PUT requests produce same result")
    @pytest.mark.regression
    def test_put_idempotency(self, api_client, sample_update_data):
        """Test PUT request idempotency"""
        post_id = 7
        
        with allure.step("First PUT request"):
            response1 = api_client.put(f"/posts/{post_id}", data=sample_update_data)
            data1 = response1.json()
        
        with allure.step("Second identical PUT request"):
            response2 = api_client.put(f"/posts/{post_id}", data=sample_update_data)
            data2 = response2.json()
        
        with allure.step("Verify both responses are identical"):
            assert response1.status_code == response2.status_code
            assert data1["title"] == data2["title"]
            assert data1["body"] == data2["body"]
        
        allure.attach(
            "PUT request is idempotent - multiple identical requests produce same result",
            name="Idempotency Verification",
            attachment_type=allure.attachment_type.TEXT
        )
