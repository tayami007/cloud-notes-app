import json
import boto3
import os
import uuid
from datetime import datetime

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(os.environ["TABLE_NAME"])

CORS_HEADERS = {
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Headers": "*",
    "Access-Control-Allow-Methods": "*"
}

def lambda_handler(event, context):
    try:
        body = json.loads(event.get("body", "{}"))
        title = body.get("title", "").strip()
        content = body.get("content", "").strip()

        if not title or not content:
            return {
                "statusCode": 400,
                "headers": CORS_HEADERS,
                "body": json.dumps({"message": "title and content are required"})
            }

        note_id = str(uuid.uuid4())
        created_at = datetime.utcnow().isoformat() + "Z"

        table.put_item(Item={
            "id": note_id,
            "title": title,
            "content": content,
            "created_at": created_at
        })

        return {
            "statusCode": 201,
            "headers": CORS_HEADERS,
            "body": json.dumps({"id": note_id, "message": "Note created"})
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "headers": CORS_HEADERS,
            "body": json.dumps({"error": str(e)})
        }
