import json
import boto3
import uuid
from datetime import datetime
from decimal import Decimal

# Initialize DynamoDB
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('EventRegistrations')

def lambda_handler(event, context):
    print(f"Received event: {json.dumps(event)}")
    
    try:
        # Support both API Gateway v1 and v2
        http_method = event.get('httpMethod') or event.get('requestContext', {}).get('http', {}).get('method', 'POST')
        
        # Handle CORS preflight
        if http_method == 'OPTIONS':
            return {
                'statusCode': 200,
                'headers': {
                    'Access-Control-Allow-Origin': '*',
                    'Access-Control-Allow-Methods': 'GET,POST,OPTIONS',
                    'Access-Control-Allow-Headers': 'Content-Type'
                },
                'body': ''
            }
        
        if http_method == 'POST':
            return handle_registration(event)
        elif http_method == 'GET':
            return get_registrations(event)
        else:
            return error_response(405, 'Method not allowed')
            
    except Exception as e:
        print(f"Error: {str(e)}")
        return error_response(500, f'Internal server error: {str(e)}')


def handle_registration(event):
    """Handle new event registration"""
    
    try:
        # Parse request body
        body = json.loads(event.get('body', '{}'))
        
        # Validate required fields
        required_fields = ['name', 'email', 'phone', 'eventDate', 'ticketType']
        for field in required_fields:
            if not body.get(field):
                return error_response(400, f'Missing required field: {field}')
        
        # Create registration record
        registration_id = str(uuid.uuid4())
        
        registration = {
            'registration_id': registration_id,
            'registrationId': registration_id,
            'name': body['name'],
            'email': body['email'],
            'phone': body['phone'],
            'company': body.get('company', 'N/A'),
            'eventDate': body['eventDate'],
            'ticketType': body['ticketType'],
            'registeredAt': datetime.utcnow().isoformat(),
            'status': 'confirmed'
        }
        
        # Save to DynamoDB
        table.put_item(Item=registration)
        
        print(f"Registration successful: {registration_id}")
        
        # Return success response
        return success_response(201, {
            'message': 'Registration successful',
            'registrationId': registration_id,
            'registration': registration
        })
        
    except json.JSONDecodeError:
        return error_response(400, 'Invalid JSON in request body')
    except Exception as e:
        print(f"Registration error: {str(e)}")
        return error_response(500, f'Registration failed: {str(e)}')


def get_registrations(event):
    """Get all event registrations"""
    
    try:
        # Scan DynamoDB table
        response = table.scan()
        
        registrations = response.get('Items', [])
        
        # Convert Decimal to float for JSON serialization
        registrations = convert_decimals(registrations)
        
        print(f"Found {len(registrations)} registrations")
        
        return success_response(200, {
            'message': 'Registrations retrieved',
            'count': len(registrations),
            'registrations': registrations
        })
        
    except Exception as e:
        print(f"Retrieval error: {str(e)}")
        return error_response(500, f'Failed to retrieve registrations: {str(e)}')


def success_response(status_code, body):
    return {
        'statusCode': status_code,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Methods': 'GET,POST,OPTIONS',
            'Access-Control-Allow-Headers': 'Content-Type'
        },
        'body': json.dumps(body)
    }

def error_response(status_code, message):
    return {
        'statusCode': status_code,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Methods': 'GET,POST,OPTIONS',
            'Access-Control-Allow-Headers': 'Content-Type'
        },
        'body': json.dumps({'error': message})
    }


def convert_decimals(obj):
    """Convert DynamoDB Decimal objects to float/int"""
    if isinstance(obj, list):
        return [convert_decimals(i) for i in obj]
    elif isinstance(obj, dict):
        return {k: convert_decimals(v) for k, v in obj.items()}
    elif isinstance(obj, Decimal):
        return float(obj) if obj % 1 else int(obj)
    else:
        return obj