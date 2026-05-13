# 🚀 AWS Deployment Guide

Complete step-by-step guide to deploy the Serverless Event Registration Portal to AWS.

## Prerequisites

- AWS Account (with free tier eligible)
- AWS CLI installed and configured
- Basic AWS knowledge

## Step 1: Create DynamoDB Table

### Via AWS Console:

1. Go to **DynamoDB** → **Tables** → **Create table**
2. **Table name:** `EventRegistrations`
3. **Partition key:** `registrationId` (String)
4. **Billing mode:** On-demand (pay per request)
5. Click **Create table**
6. Wait for table to be ACTIVE

### Via AWS CLI:

```bash
aws dynamodb create-table \
    --table-name EventRegistrations \
    --attribute-definitions AttributeName=registrationId,AttributeType=S \
    --key-schema AttributeName=registrationId,KeyType=HASH \
    --billing-mode PAY_PER_REQUEST
```

---

## Step 2: Create Lambda Function

### Via AWS Console:

1. Go to **Lambda** → **Create function**
2. **Function name:** `EventRegistrationFunction`
3. **Runtime:** Python 3.9
4. **Architecture:** x86_64
5. Click **Create function**

### Add Code:

1. Copy code from `backend/lambda_function.py`
2. Paste into Lambda editor
3. Click **Deploy**

### Add DynamoDB Permission:

1. Go to **Configuration** → **Permissions**
2. Click on **Execution role**
3. Click **Add permissions** → **Create inline policy**
4. Policy name: `DynamoDBAccess`
5. Service: DynamoDB
6. Actions: `dynamodb:PutItem`, `dynamodb:Scan`
7. Resources: Select your EventRegistrations table
8. Click **Create policy**

---

## Step 3: Create API Gateway

### Create REST API:

1. Go to **API Gateway** → **Create API** → **REST API**
2. **API name:** `EventRegistrationAPI`
3. Click **Create API**

### Create Registrations Resource:

1. Click **Create resource**
2. **Resource name:** `registrations`
3. Click **Create resource**

### Create POST Method:

1. Click on `/registrations`
2. **Create method** → **POST**
3. **Integration type:** Lambda Function
4. **Lambda Function:** EventRegistrationFunction
5. Click **Create**
6. Click **Enable CORS**
7. Check `POST`
8. Click **Save**

### Create GET Method:

1. Click on `/registrations`
2. **Create method** → **GET**
3. **Integration type:** Lambda Function
4. **Lambda Function:** EventRegistrationFunction
5. Click **Create**
6. Click **Enable CORS**
7. Check `GET`
8. Click **Save**

### Deploy API:

1. Click **Deploy API**
2. **Stage name:** `prod`
3. Click **Deploy**
4. **Copy Invoke URL** (you'll need this!)

Example URL:https://abc123xyz.execute-api.us-east-1.amazonaws.com/prod
---

## Step 4: Update Frontend

In `frontend/script.js`, update:

```javascript
const API_URL = 'https://abc123xyz.execute-api.us-east-1.amazonaws.com/prod/registrations';
```

Replace with your actual API Gateway URL.

---

## Step 5: Deploy Frontend to S3

### Create S3 Bucket:

1. Go to **S3** → **Create bucket**
2. **Bucket name:** `event-portal-chaithra-2024`
3. **Block public access:** Uncheck all
4. Click **Create bucket**

### Enable Static Website Hosting:

1. Click on your bucket
2. Go to **Properties**
3. Scroll to **Static website hosting**
4. Click **Edit**
5. **Enable:** Static website hosting
6. **Index document:** `index.html`
7. Click **Save changes**

### Upload Files:

1. Go to **Objects**
2. Click **Upload**
3. Add files:
   - `frontend/index.html`
   - `frontend/style.css`
   - `frontend/script.js`
4. Click **Upload**

### Make Files Public:

1. Select all uploaded files
2. Click **Actions** → **Make public**
3. Confirm

### Get Website URL:

1. Go to **Properties**
2. Scroll to **Static website hosting**
3. Copy **Bucket website endpoint**

Example:http://event-portal-chaithra-2024.s3-website-us-east-1.amazonaws.com

---

## Step 6: Test Your Application

1. Open your S3 website URL in browser
2. Fill out the registration form
3. Click "Register Now"
4. You should see success message
5. Check DynamoDB table for new registration

---

## Verify in DynamoDB:

1. Go to **DynamoDB** → **Tables** → **EventRegistrations**
2. Click **Explore table items**
3. You should see your registration!

---

## Cost Estimation

| Service | Estimate | Explanation |
|---------|----------|-------------|
| Lambda | Free | ~1M free requests/month |
| DynamoDB | ~$0.25 | Pay per write (~$0.0000013 per write) |
| S3 | ~$0.50 | Storage + requests |
| API Gateway | ~$3.50 | Per million requests |
| **Total** | **~$4/month** | Very affordable! |

---

## Troubleshooting

### CORS Error?
- Make sure CORS is enabled in API Gateway
- Check your API URL in script.js

### Lambda Timeout?
- Increase timeout in Lambda Configuration
- Check DynamoDB table exists

### Form not submitting?
- Check browser console for errors (F12)
- Verify API URL is correct
- Check Lambda function has DynamoDB permissions

---

## Next Steps

1. ✅ Add CloudFront for CDN
2. ✅ Add CloudWatch logging
3. ✅ Add email notifications
4. ✅ Add admin dashboard
5. ✅ Add payment integration

---

## Support

For issues, check AWS documentation or contact the author.