# 🎉 Serverless Event Registration Portal

A fully serverless event registration application built with AWS services. Register attendees, manage data, and scale automatically!

## 🎯 Features

- **Event Registration Form** - Beautiful, responsive registration form
- **Serverless Backend** - AWS Lambda + API Gateway
- **Database** - AWS DynamoDB for scalable storage
- **Static Hosting** - AWS S3 for frontend
- **No Servers to Manage** - Fully serverless architecture
- **Auto-Scaling** - Handles traffic spikes automatically

## 🛠️ Technology Stack

### Frontend
- HTML5
- CSS3 (Responsive Design)
- JavaScript (Vanilla - no frameworks)

### Backend
- AWS Lambda (Python)
- AWS API Gateway (REST API)
- AWS DynamoDB (NoSQL Database)
- AWS S3 (Static Site Hosting)

## 📁 Project Structure
## 🚀 Quick Start

### 1. Deploy Backend (AWS Lambda + DynamoDB)

**Create DynamoDB Table:**
- Table name: `EventRegistrations`
- Primary key: `registrationId` (String)
- Billing mode: On-demand

**Create Lambda Function:**
- Runtime: Python 3.9+
- Function name: `EventRegistrationFunction`
- Copy code from `backend/lambda_function.py`
- Add permissions for DynamoDB access

**Create API Gateway:**
- REST API
- Create POST and GET methods
- Enable CORS
- Deploy to stage

### 2. Deploy Frontend (AWS S3)

**Create S3 Bucket:**
- Bucket name: `event-portal-[your-username]`
- Enable static website hosting
- Upload `frontend/` files

### 3. Update API URL

In `frontend/script.js`, replace:
```javascript
const API_URL = 'https://your-api-gateway-url/registrations';
```

With your actual API Gateway URL.

## 📋 Registration Data

Each registration stores:
- **registrationId** - Unique ID
- **name** - Full name
- **email** - Email address
- **phone** - Phone number
- **company** - Company name (optional)
- **eventDate** - Selected event date
- **ticketType** - Ticket type (Basic/Pro/Enterprise)
- **registeredAt** - Registration timestamp
- **status** - Confirmation status

## 💡 How It Works

1. **User fills form** → Clicks "Register Now"
2. **JavaScript validates** → Sends POST request to Lambda
3. **Lambda processes** → Stores in DynamoDB
4. **Success message** → Shows confirmation to user
5. **Data persists** → Available for retrieval anytime

## 🔒 Security Features

- ✅ Input validation on frontend and backend
- ✅ CORS enabled for API access
- ✅ DynamoDB encryption at rest
- ✅ IAM roles for Lambda permissions
- ✅ HTTPS for API Gateway

## 📊 Pricing (AWS)

- **Lambda**: Free tier covers ~1M requests/month
- **DynamoDB**: On-demand billing (~$0.25 per million writes)
- **S3**: ~$0.023 per GB stored
- **API Gateway**: ~$3.50 per million requests

**Total estimated cost for small events: <$1/month**

## 🎓 Learning Outcomes

This project demonstrates:
- ✅ Serverless architecture design
- ✅ AWS Lambda functions
- ✅ NoSQL database design (DynamoDB)
- ✅ REST API creation
- ✅ Frontend-backend integration
- ✅ Responsive web design
- ✅ Production deployment

## 📝 Author

**Chaithra K**  
Christ University, 3rd Year CS Student  
Email: chaithrak2506@gmail.com  
GitHub: [chaithrak2506](https://github.com/chaithrak2506)

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Support

For issues or questions, please refer to `deployment_guide.md` or contact the author.