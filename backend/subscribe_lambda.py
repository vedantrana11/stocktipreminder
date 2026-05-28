import json
import boto3
import os
import uuid
from datetime import datetime

# Initialize DynamoDB client
dynamodb = boto3.resource('dynamodb')
table_name = os.environ.get('SUBSCRIBERS_TABLE', 'StockSubscribers')
table = dynamodb.Table(table_name)

def lambda_handler(event, context):
    try:
        # Support both direct invocation and API Gateway proxy integration
        body = event.get('body')
        if body and isinstance(body, str):
            data = json.loads(body)
        else:
            data = event
            
        email = data.get('email')
        
        if not email:
            return {
                'statusCode': 400,
                'headers': {
                    'Access-Control-Allow-Origin': '*',
                    'Access-Control-Allow-Headers': 'Content-Type',
                    'Access-Control-Allow-Methods': 'OPTIONS,POST'
                },
                'body': json.dumps({'message': 'Email is required'})
            }
            
        # Store subscriber in DynamoDB
        subscriber_id = str(uuid.uuid4())
        timestamp = datetime.utcnow().isoformat()
        
        table.put_item(
            Item={
                'id': subscriber_id,
                'email': email,
                'createdAt': timestamp,
                'isActive': True
            }
        )
        
        return {
            'statusCode': 200,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Headers': 'Content-Type',
                'Access-Control-Allow-Methods': 'OPTIONS,POST'
            },
            'body': json.dumps({'message': 'Successfully subscribed!', 'id': subscriber_id})
        }
        
    except Exception as e:
        print(f"Error: {str(e)}")
        return {
            'statusCode': 500,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Headers': 'Content-Type',
                'Access-Control-Allow-Methods': 'OPTIONS,POST'
            },
            'body': json.dumps({'message': 'Internal server error'})
        }
