"""
JSON Schema Validation Utility
Validates API responses against JSON schemas
"""
import json
from typing import Dict, Any, List
import jsonschema
from jsonschema import validate, ValidationError, Draft7Validator
import pytest


class SchemaValidator:
    """Utility class for JSON schema validation"""
    
    @staticmethod
    def validate_response(response_data: Dict[str, Any], schema: Dict[str, Any]) -> bool:
        """
        Validate JSON response against schema
        
        Args:
            response_data: API response data to validate
            schema: JSON schema to validate against
            
        Returns:
            True if validation passes
            
        Raises:
            ValidationError: If response doesn't match schema
        """
        try:
            validate(instance=response_data, schema=schema)
            return True
        except ValidationError as e:
            pytest.fail(f"Schema validation failed: {e.message}")
    
    @staticmethod
    def validate_and_log(response_data: Dict[str, Any], schema: Dict[str, Any], 
                        test_name: str = "") -> bool:
        """
        Validate response and log validation details
        
        Args:
            response_data: API response data
            schema: JSON schema
            test_name: Name of the test for logging
            
        Returns:
            True if validation passes
        """
        try:
            validate(instance=response_data, schema=schema)
            print(f"✓ Schema validation passed for {test_name}")
            return True
        except ValidationError as e:
            print(f"✗ Schema validation failed for {test_name}")
            print(f"  Error: {e.message}")
            print(f"  Path: {list(e.path)}")
            raise
    
    @staticmethod
    def get_schema_errors(response_data: Dict[str, Any], schema: Dict[str, Any]) -> List[str]:
        """
        Get all validation errors without raising exception
        
        Args:
            response_data: API response data
            schema: JSON schema
            
        Returns:
            List of error messages
        """
        validator = Draft7Validator(schema)
        errors = []
        
        for error in sorted(validator.iter_errors(response_data), key=str):
            errors.append(f"{error.message} at {list(error.path)}")
        
        return errors


# Common JSON schemas for testing

USER_SCHEMA = {
    "type": "object",
    "properties": {
        "id": {"type": "integer"},
        "name": {"type": "string"},
        "email": {"type": "string", "format": "email"},
        "username": {"type": "string"},
        "phone": {"type": "string"},
        "website": {"type": "string"},
        "company": {
            "type": "object",
            "properties": {
                "name": {"type": "string"},
                "catchPhrase": {"type": "string"}
            }
        }
    },
    "required": ["id", "name", "email"]
}

POST_SCHEMA = {
    "type": "object",
    "properties": {
        "userId": {"type": "integer"},
        "id": {"type": "integer"},
        "title": {"type": "string"},
        "body": {"type": "string"}
    },
    "required": ["userId", "id", "title", "body"]
}

COMMENT_SCHEMA = {
    "type": "object",
    "properties": {
        "postId": {"type": "integer"},
        "id": {"type": "integer"},
        "name": {"type": "string"},
        "email": {"type": "string", "format": "email"},
        "body": {"type": "string"}
    },
    "required": ["postId", "id", "name", "email", "body"]
}

CREATED_RESOURCE_SCHEMA = {
    "type": "object",
    "properties": {
        "id": {"type": "integer"},
        "title": {"type": "string"},
        "body": {"type": "string"},
        "userId": {"type": "integer"}
    },
    "required": ["id"]
}

ERROR_SCHEMA = {
    "type": "object",
    "properties": {
        "error": {"type": "string"},
        "message": {"type": "string"},
        "status": {"type": "integer"}
    }
}
