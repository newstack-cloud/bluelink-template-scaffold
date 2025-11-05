"""
Sample handler for updating resources.

This is a demonstration file showing how a Celerity handler might be implemented.
For production use, refer to the Celerity Framework documentation at:
https://celerityframework.io

This example showcases Celerity's key features:
- Automatic configuration from linked resources
- Cloud-agnostic datastore access
- No manual environment variable management
"""

import json
from typing import Any, Dict

# Celerity SDK provides automatic configuration based on blueprint links
# from celerity import get_datastore, get_config


def handler(event: Dict[str, Any], context: Any) -> Dict[str, Any]:
    """
    Handle PATCH /resources/{resourceId} requests.

    This handler demonstrates Celerity's convention-over-configuration approach:
    - Datastore is automatically discovered via blueprint labels
    - SDK provides pre-configured clients
    - No manual credential or connection management

    Args:
        event: Request event containing path parameters, body, headers, etc.
        context: Execution context with runtime information

    Returns:
        API Gateway compatible response with statusCode and body
    """

    # Extract resource ID from path parameters
    resource_id = event.get("pathParameters", {}).get("resourceId")

    if not resource_id:
        return {
            "statusCode": 400,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({
                "error": "Missing resourceId in path"
            })
        }

    # Parse request body
    try:
        body = json.loads(event.get("body", "{}"))
    except json.JSONDecodeError:
        return {
            "statusCode": 400,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({
                "error": "Invalid JSON in request body"
            })
        }

    # CELERITY SDK USAGE (commented out for demonstration)
    # ===================================================
    # Get datastore client automatically configured from linked resources
    # No need to manage connection strings, credentials, or environment variables!
    #
    # datastore = get_datastore("resourceStore")  # Name from blueprint
    #
    # # Cloud-agnostic operations work on DynamoDB, Firestore, Cosmos DB, etc.
    # resource = datastore.get(resource_id)
    # if not resource:
    #     return {"statusCode": 404, "body": json.dumps({"error": "Resource not found"})}
    #
    # # Update with cloud-agnostic API
    # updated_resource = datastore.update(
    #     resource_id,
    #     {
    #         "title": body.get("title", resource.get("title")),
    #         "description": body.get("description", resource.get("description")),
    #         "updatedAt": context.timestamp
    #     }
    # )
    #
    # # Access configuration derived from links
    # config = get_config()
    # api_name = config.get("api.name")  # Automatically populated from linked API

    # For demonstration (without SDK), return mock response
    response_data = {
        "id": resource_id,
        "title": body.get("title", "Updated Resource"),
        "description": body.get("description", ""),
        "updatedAt": "2025-11-05T12:00:00Z",
        "message": "In production, this would use the Celerity SDK for cloud-agnostic data access"
    }

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*"
        },
        "body": json.dumps(response_data)
    }
