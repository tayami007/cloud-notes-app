import json
import boto3
import os

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(os.environ["TABLE_NAME"])

CORS_HEADERS = {
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Headers": "*",
    "Access-Control-Allow-Methods": "*"
}

def lambda_handler(event, context):

    qs = event.get("queryStringParameters") or {}
    note_id = qs.get("id") if qs else None

    try:
        if note_id:
            result = table.get_item(Key={"id": note_id})
            item = result.get("Item")

            if not item:
                return {
                    "statusCode": 404,
                    "headers": CORS_HEADERS,
                    "body": json.dumps({"message": "Note not found"})
                }

            return {
                "statusCode": 200,
                "headers": CORS_HEADERS,
                "body": json.dumps(item)
            }

        # else: get all notes
        scan = table.scan()
        notes = scan.get("Items", [])

        return {
            "statusCode": 200,
            "headers": CORS_HEADERS,
            "body": json.dumps(notes)
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "headers": CORS_HEADERS,
            "body": json.dumps({"error": str(e)})
        }
