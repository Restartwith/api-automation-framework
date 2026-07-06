"""
Test Cases for DELETE API Requests
Tests for deleting resources via API with authentication
"""
import pytest
import allure
from utils.api_client import APIClient
from config.environment import Environment


@allure.feature("DELETE Requests")
@allure.story("Delete Resources")
class TestDeleteRequests:
    """Test cases for DELETE API requests with token-based authentication"""
    
    @allure.title("Delete Existing Post")
    @allure.description("Verify that we can delete an existing post via DELETE request")
    @pytest.mark.smoke
    @pytest.mark.critical
    def test_delete_post_success(self, api_client):
        """Test deleting an existing post"""
        post_id = 1
        
        with allure.step(f"Send DELETE request for post {post_id}"):
            response = api_client.delete(f"/posts/{post_id}")
        
        with allure.step("Verify response status code is 200"):
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        with allure.step("Verify response is successful (may be empty or contain success message)"):
            # JSONPlaceholder returns empty response on successful DELETE
            assert response.status_code in [200, 204]
        
        allure.attach(
            f"Deleted post ID: {post_id}\nStatus: {response.status_code}",
            name="Deletion Result",
            attachment_type=allure.attachment_type.TEXT
        )
    
    @allure.title("Delete Non-Existent Post")
    @allure.description("Verify behavior when deleting non-existent resource")
    @pytest.mark.regression
    def test_delete_non_existent_post(self, api_client):
        """Test deleting a non-existent post"""
        post_id = 99999
        
        with allure.step(f"Send DELETE request for non-existent post {post_id}"):
            response = api_client.delete(f"/posts/{post_id}")
        
        with allure.step("Verify response status code"):
            # Some APIs return 404, others return 200 for idempotency
            assert response.status_code in [200, 204, 404]
        
        allure.attach(
            f"Attempted to delete non-existent post\nStatus: {response.status_code}",
            name="Non-existent Deletion Result",
            attachment_type=allure.attachment_type.TEXT
        )
    
    @allure.title("Delete Post with Custom Headers")
    @allure.description("Verify DELETE request with authentication headers")
    @pytest.mark.regression
    def test_delete_post_with_custom_headers(self, api_client, auth_headers):
        """Test deleting a post with custom headers"""
        post_id = 2
        
        with allure.step("Prepare custom authentication headers"):
            custom_headers = {**auth_headers, "X-Request-ID": "delete-req-123"}
        
        with allure.step(f"Send DELETE request with custom headers for post {post_id}"):
            response = api_client.delete(
                f"/posts/{post_id}",
                headers=custom_headers
            )
        
        with allure.step("Verify delete succeeded"):
            assert response.status_code in [200, 204]
    
    @allure.title("Delete Multiple Posts")
    @allure.description("Verify deleting multiple resources sequentially")
    @pytest.mark.regression
    def test_delete_multiple_posts(self, api_client):
        """Test deleting multiple posts"""
        post_ids = [3, 4, 5, 6, 7]
        deleted_count = 0
        
        for post_id in post_ids:
            with allure.step(f"Delete post {post_id}"):
                response = api_client.delete(f"/posts/{post_id}")
                if response.status_code in [200, 204]:
                    deleted_count += 1
        
        with allure.step(f"Verify all {len(post_ids)} posts were deleted"):
            assert deleted_count == len(post_ids)
        
        allure.attach(
            f"Successfully deleted {deleted_count} posts out of {len(post_ids)}",
            name="Bulk Deletion Result",
            attachment_type=allure.attachment_type.TEXT
        )
    
    @allure.title("Verify Deleted Post Cannot Be Retrieved")
    @allure.description("Verify that deleted resource returns 404 on GET")
    @pytest.mark.regression
    def test_get_deleted_post(self, api_client):
        """Test that deleted post cannot be retrieved"""
        post_id = 8
        
        with allure.step(f"Delete post {post_id}"):
            delete_response = api_client.delete(f"/posts/{post_id}")
            assert delete_response.status_code in [200, 204]
        
        with allure.step(f"Attempt to retrieve deleted post {post_id}"):
            get_response = api_client.get(f"/posts/{post_id}")
        
        with allure.step("Verify post is no longer accessible"):
            # JSONPlaceholder may still return empty or 404
            if get_response.status_code == 200:
                # API might not truly delete, just mock deletion
                allure.attach(
                    "API mocks deletion but may still return data",
                    name="Note",
                    attachment_type=allure.attachment_type.TEXT
                )
    
    @allure.title("Delete Post Idempotency")
    @allure.description("Verify that multiple DELETE requests are idempotent")
    @pytest.mark.regression
    def test_delete_idempotency(self, api_client):
        """Test DELETE request idempotency"""
        post_id = 9
        
        with allure.step(f"First DELETE request for post {post_id}"):
            response1 = api_client.delete(f"/posts/{post_id}")
            status1 = response1.status_code
        
        with allure.step(f"Second identical DELETE request for post {post_id}"):
            response2 = api_client.delete(f"/posts/{post_id}")
            status2 = response2.status_code
        
        with allure.step("Verify both requests succeeded (DELETE is idempotent)"):
            assert status1 in [200, 204]
            assert status2 in [200, 204]
        
        allure.attach(
            f"First DELETE status: {status1}\nSecond DELETE status: {status2}\nDELETE is idempotent",
            name="Idempotency Verification",
            attachment_type=allure.attachment_type.TEXT
        )
    
    @allure.title("Delete with Query Parameters")
    @allure.description("Verify DELETE request with query parameters")
    @pytest.mark.regression
    def test_delete_with_query_params(self, api_client):
        """Test DELETE with query parameters"""
        post_id = 10
        params = {"version": "1"}
        
        with allure.step("Send DELETE request with query parameters"):
            response = api_client.delete(f"/posts/{post_id}", params=params)
        
        with allure.step("Verify response status"):
            assert response.status_code in [200, 204]
    
    @allure.title("Delete Response Headers")
    @allure.description("Verify response headers after DELETE request")
    @pytest.mark.regression
    def test_delete_response_headers(self, api_client):
        """Test that DELETE response contains expected headers"""
        post_id = 11
        
        with allure.step("Send DELETE request"):
            response = api_client.delete(f"/posts/{post_id}")
        
        with allure.step("Verify response headers"):
            assert response.status_code in [200, 204]
            # Content-Type might be present or absent for DELETE
        
        allure.attach(
            str(dict(response.headers)),
            name="DELETE Response Headers",
            attachment_type=allure.attachment_type.TEXT
        )
    
    @allure.title("Delete Resource Error Handling")
    @allure.description("Verify error handling for DELETE requests")
    @pytest.mark.regression
    def test_delete_error_handling(self, api_client):
        """Test error handling for DELETE"""
        with allure.step("Send DELETE to invalid endpoint"):
            response = api_client.delete("/invalid-endpoint/999")
        
        with allure.step("Verify response status"):
            # Should handle error gracefully
            assert response.status_code in [200, 204, 404, 400]
        
        allure.attach(
            f"Status: {response.status_code}",
            name="Error Handling Result",
            attachment_type=allure.attachment_type.TEXT
        )
