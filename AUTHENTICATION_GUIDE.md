# Complete Authentication Flow Guide

## 🚀 Authentication Endpoints

Your FastAPI backend now includes a complete authentication system with the following endpoints:

### Public Endpoints (No Auth Required)

#### 1. **User Signup**
```bash
POST /api/v1/auth/signup
```
**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "securepassword123",
  "username": "username"  // Optional, defaults to email prefix
}
```
**Response:**
```json
{
  "user": {
    "id": "user-uuid",
    "username": "username",
    "email": "user@example.com",
    "is_active": true,
    "created_at": "2024-01-01T00:00:00Z"
  },
  "session": {
    "access_token": "jwt-token",
    "token_type": "bearer",
    "refresh_token": "refresh-token",
    "expires_in": 3600
  }
}
```

#### 2. **User Login**
```bash
POST /api/v1/auth/login
```
**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "securepassword123"
}
```
**Response:** Same as signup response

#### 3. **Password Reset Request**
```bash
POST /api/v1/auth/forgot-password
```
**Request Body:**
```json
{
  "email": "user@example.com"
}
```
**Response:**
```json
{
  "message": "Password reset email sent successfully",
  "success": true
}
```

### Protected Endpoints (Auth Required)

#### 4. **Get Current User**
```bash
GET /api/v1/auth/me
```
**Headers:** `Authorization: Bearer <jwt-token>`
**Response:**
```json
{
  "id": "user-uuid",
  "username": "username",
  "email": "user@example.com",
  "is_active": true,
  "created_at": "2024-01-01T00:00:00Z"
}
```

#### 5. **Refresh Token**
```bash
POST /api/v1/auth/refresh
```
**Request Body:**
```json
{
  "refresh_token": "refresh-token"
}
```
**Response:** Same as login response

#### 6. **Logout**
```bash
POST /api/v1/auth/logout
```
**Headers:** `Authorization: Bearer <jwt-token>`
**Response:**
```json
{
  "message": "Successfully logged out",
  "success": true
}
```

#### 7. **Reset Password**
```bash
POST /api/v1/auth/reset-password
```
**Request Body:**
```json
{
  "token": "reset-token",
  "password": "newpassword123"
}
```
**Response:**
```json
{
  "message": "Password reset successfully",
  "success": true
}
```

## 🔧 Testing the Authentication Flow

### 1. **Using the Test Script**
```bash
# Run the complete auth flow test
uv run python scripts/test_auth.py
```

### 2. **Manual Testing with curl**

#### Signup
```bash
curl -X POST http://localhost:8000/api/v1/auth/signup \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "testpassword123",
    "username": "testuser"
  }'
```

#### Login
```bash
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "testpassword123"
  }'
```

#### Access Protected Endpoint
```bash
# Use the access_token from login response
curl -H "Authorization: Bearer <your-access-token>" \
  http://localhost:8000/api/v1/betting/games
```

### 3. **Using the API Documentation**
Visit http://localhost:8000/docs to see the interactive Swagger UI documentation.

## 🔐 Security Features

### JWT Token Management
- **Access Tokens**: Short-lived (1 hour by default)
- **Refresh Tokens**: Long-lived for token renewal
- **Automatic Validation**: All protected endpoints validate tokens
- **Secure Storage**: Tokens should be stored securely in your frontend

### Password Security
- **Minimum Length**: 8 characters required
- **Email Validation**: Proper email format validation
- **Password Reset**: Secure token-based password reset
- **Account Confirmation**: Email confirmation required (configurable)

### Error Handling
- **401 Unauthorized**: Invalid or expired tokens
- **403 Forbidden**: Missing authentication
- **400 Bad Request**: Invalid input data
- **500 Internal Server Error**: Server-side errors

## 🚀 Frontend Integration

### React with Supabase Client
```javascript
import { createClient } from '@supabase/supabase-js'

const supabase = createClient(
  'https://your-project.supabase.co',
  'your-anon-key'
)

// Signup
const { data, error } = await supabase.auth.signUp({
  email: 'user@example.com',
  password: 'password123'
})

// Login
const { data, error } = await supabase.auth.signInWithPassword({
  email: 'user@example.com',
  password: 'password123'
})

// Get session
const { data: { session } } = await supabase.auth.getSession()

// Make authenticated requests to your FastAPI backend
const response = await fetch('http://localhost:8000/api/v1/betting/games', {
  headers: {
    'Authorization': `Bearer ${session.access_token}`,
    'Content-Type': 'application/json'
  }
})
```

### Token Management
```javascript
// Store tokens securely
localStorage.setItem('access_token', session.access_token)
localStorage.setItem('refresh_token', session.refresh_token)

// Use tokens for API calls
const token = localStorage.getItem('access_token')
const response = await fetch('/api/v1/betting/games', {
  headers: {
    'Authorization': `Bearer ${token}`
  }
})

// Handle token refresh
if (response.status === 401) {
  // Token expired, refresh it
  const { data } = await supabase.auth.refreshSession()
  // Retry the request with new token
}
```

## 🛠️ Configuration

### Environment Variables
Make sure your `.env` file has the correct Supabase credentials:
```env
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_ANON_KEY=your-anon-key
SUPABASE_SERVICE_ROLE_KEY=your-service-role-key
```

### CORS Configuration
Update CORS origins in your `.env` file:
```env
BACKEND_CORS_ORIGINS=["http://localhost:3000","http://localhost:5173"]
```

## 📝 Next Steps

1. **Set up Supabase project** and update credentials
2. **Test authentication flow** with real credentials
3. **Build React frontend** with Supabase client
4. **Implement token management** in your frontend
5. **Add user profile management** if needed
6. **Set up email templates** in Supabase for password reset

## 🔍 Troubleshooting

### Common Issues

1. **"Failed to create user account"**
   - Check Supabase credentials in `.env`
   - Verify Supabase project is active
   - Check email confirmation settings

2. **"Invalid email or password"**
   - Verify user exists in Supabase
   - Check password requirements
   - Ensure email is confirmed

3. **"Not authenticated" errors**
   - Verify token is valid and not expired
   - Check Authorization header format
   - Ensure token is from correct Supabase project

4. **CORS errors**
   - Update `BACKEND_CORS_ORIGINS` in `.env`
   - Add your frontend URL to allowed origins
