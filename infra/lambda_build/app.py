import json

def handler(event, context):
    # Minimal response compatible with ALB → Lambda
    return {
        "statusCode": 200,
        "statusDescription": "200 OK",
        "isBase64Encoded": False,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps({
            "status": "ok",
            "message": "hello from lambda"
        })
    }
