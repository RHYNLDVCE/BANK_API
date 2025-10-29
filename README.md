# Banking API

A Django REST API for a banking system that supports user management, account creation, and transactions.

## Prerequisites

- Python 3.11
- Docker and Docker Compose
- PostgreSQL

## Running the Project

Using Docker:
```bash
docker-compose up --build
```

## API Endpoints

### Authentication

#### Register a New User
- **URL**: `/api/register/`
- **Method**: POST
- **Access**: Public
- **Body**:
```json
{
    "email": "user@example.com",
    "password": "yourpassword",
    "first_name": "John",
    "last_name": "Doe"
}
```

#### Login
- **URL**: `/api/login/`
- **Method**: POST
- **Access**: Public
- **Body**:
```json
{
    "email": "user@example.com",
    "password": "yourpassword"
}
```
- **Returns**: Authentication token

### Account Management

#### View Own Account
- **URL**: `/api/account/`
- **Method**: GET
- **Access**: Authenticated Users
- **Header**: `Authorization: Token <your-token>`

#### Create Account (Staff Only)
- **URL**: `/api/accounts/create/`
- **Method**: POST
- **Access**: Staff Users
- **Header**: `Authorization: Token <your-token>`
- **Body**:
```json
{
    "user": <user_id>
}
```

#### View All Accounts (Staff Only)
- **URL**: `/api/accounts/all/`
- **Method**: GET
- **Access**: Staff Users
- **Header**: `Authorization: Token <your-token>`

### Transactions

#### Deposit (Staff Only)
- **URL**: `/api/deposit/`
- **Method**: POST
- **Access**: Staff Users
- **Header**: `Authorization: Token <your-token>`
- **Body**:
```json
{
    "account_number": 123456789,
    "amount": "100.00"
}
```

#### Withdraw
- **URL**: `/api/withdraw/`
- **Method**: POST
- **Access**: Regular Users
- **Header**: `Authorization: Token <your-token>`
- **Body**:
```json
{
    "amount": "50.00"
}
```

#### Transfer
- **URL**: `/api/transfer/`
- **Method**: POST
- **Access**: Regular Users
- **Header**: `Authorization: Token <your-token>`
- **Body**:
```json
{
    "amount": "75.00",
    "recipient_account_number": 987654321
}
```

### User Management

#### User Lookup (Staff Only)
- **URL**: `/api/users/lookup/`
- **Method**: GET
- **Access**: Staff Users
- **Header**: `Authorization: Token <your-token>`
- **Query Parameters**: `?email=user@example.com`

## User Types

The system supports two types of users:
1. **Regular Users** (`REGULAR`)
   - Can view their own account
   - Can withdraw from their account
   - Can transfer money to other accounts

2. **Staff Users** (`STAFF`)
   - Can view all accounts
   - Can create accounts for users
   - Can make deposits to any account
   - Can look up users by email

## Security Features

- Token-based authentication
- Role-based access control
- Atomic transactions
- Input validation
- Password hashing
- CORS protection

## Database

The project uses PostgreSQL as its database, configured through Docker Compose.# DRF_bank_api
