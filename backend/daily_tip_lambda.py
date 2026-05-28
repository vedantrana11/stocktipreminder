import json
import boto3
import os
import random

# Initialize SNS client
sns = boto3.client('sns')
sns_topic_arn = os.environ.get('SNS_TOPIC_ARN')

# Sample dummy data for stock tips
STOCK_TIPS = [
    {"symbol": "AAPL", "action": "BUY", "reason": "Strong earnings expected in upcoming quarter and new product lineup."},
    {"symbol": "MSFT", "action": "HOLD", "reason": "Cloud growth remains steady, but valuation is currently high."},
    {"symbol": "TSLA", "action": "SELL", "reason": "Increased competition in EV market and margin compression."},
    {"symbol": "AMZN", "action": "BUY", "reason": "E-commerce volume recovering and AWS showing robust margins."},
    {"symbol": "NVDA", "action": "BUY", "reason": "Unprecedented demand for AI chips continues to drive revenue."},
]

def lambda_handler(event, context):
    try:
        # 1. Fetch the daily tip (random for now, replace with API later)
        tip = random.choice(STOCK_TIPS)
        
        message = f"Daily Stock Insight:\n\nSymbol: {tip['symbol']}\nRecommendation: {tip['action']}\n\nAnalysis: {tip['reason']}\n\nRemember to do your own research before trading!"
        subject = f"Stock Tip: {tip['symbol']} - {tip['action']}"
        
        # 2. Publish to SNS topic
        if sns_topic_arn:
            response = sns.publish(
                TopicArn=sns_topic_arn,
                Message=message,
                Subject=subject
            )
            print(f"Successfully published to SNS. MessageId: {response['MessageId']}")
            
            return {
                'statusCode': 200,
                'body': json.dumps({'message': 'Daily tip sent successfully', 'tip': tip})
            }
        else:
            print("SNS_TOPIC_ARN is not configured.")
            return {
                'statusCode': 500,
                'body': json.dumps({'message': 'SNS Topic not configured'})
            }
            
    except Exception as e:
        print(f"Error: {str(e)}")
        return {
            'statusCode': 500,
            'body': json.dumps({'message': 'Failed to send daily tip', 'error': str(e)})
        }
