# 📈 Stock Daily Tip Reminder

A fully automated, 100% serverless web application that delivers curated, data-driven daily stock tips directly to subscribers' email inboxes. Built exclusively using Amazon Web Services (AWS) cloud infrastructure.

## 🚀 Features
- **Serverless Architecture:** Utilizes AWS Lambda and API Gateway for zero-maintenance backend processing.
- **Automated Delivery:** Amazon EventBridge triggers daily emails automatically without human intervention.
- **Modern UI:** A beautiful, responsive frontend built with Glassmorphism design principles, dark mode, and micro-animations.
- **Cost Effective:** Cloud resources scale down to $0 when not in use.

## 🏗️ Architecture & AWS Services Used
This project integrates five core AWS Services into a cohesive, event-driven pipeline:
1. **Amazon S3:** Hosts the static frontend files (HTML/CSS/JS) for ultra-fast global delivery.
2. **Amazon API Gateway:** Acts as the HTTP endpoint to receive subscriber emails from the frontend.
3. **AWS Lambda:** 
   - `SubscribeFunction`: Processes incoming API requests and securely saves them.
   - `DailyTipFunction`: Fetches stock data and triggers the email broadcast.
4. **Amazon DynamoDB:** A highly scalable NoSQL database that securely stores subscriber information and timestamps.
5. **Amazon SNS & EventBridge:** EventBridge acts as a daily Cron Job to wake up the system, and SNS blasts out the emails to all registered subscribers simultaneously.

## 📂 Project Structure
```text
/
├── frontend/
│   ├── index.html        # Main landing page
│   ├── style.css         # UI Styling (Glassmorphism & animations)
│   └── app.js            # Handles form submission & API fetch requests
├── backend/
│   ├── subscribe_lambda.py  # Stores emails in DynamoDB
│   └── daily_tip_lambda.py  # Fetches tips and publishes to SNS
└── template.yaml         # AWS SAM Infrastructure-as-Code template
```

## ⚙️ How it works
1. **Subscription:** A user visits the S3-hosted website and enters their email. The browser sends a `POST` request to the API Gateway. The API Gateway triggers `subscribe_lambda.py`, which saves the email to the `StockSubscribers` DynamoDB table.
2. **Notification:** Every day at 2:00 PM UTC, an EventBridge Schedule triggers the `daily_tip_lambda.py`. The script fetches a stock insight and publishes it to an Amazon SNS topic. SNS immediately delivers the formatted tip to all verified email inboxes.

## 🛠️ Deployment (Infrastructure as Code)
If you have the AWS CLI and SAM CLI configured, you can deploy this entire architecture in seconds using the included `template.yaml` file:
```bash
sam build
sam deploy --guided
```
*(Note: If deploying in an AWS Academy Learner Lab environment, manual deployment via the AWS Console is required due to IAM role restrictions on the `LabRole`.)*
