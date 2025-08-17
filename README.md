# Against The Spread API

A production-ready FastAPI backend service for sports betting analytics with complete Supabase authentication.

## 🏗️ Project Structure

```
against_the_spread/
├── app/
│   ├── core/           # Configuration, logging, security
│   ├── api/            # API routes and endpoints
│   ├── models/         # Pydantic schemas
│   ├── services/       # Business logic
│   └── utils/          # Helper functions
├── tests/              # Test suite
├── scripts/            # Test and utility scripts
├── pyproject.toml      # Project configuration
└── README.md
```

## 🚀 Setup

### Using uv (Recommended)

1. Install uv if you haven't already:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

2. Create a virtual environment and install dependencies:
```bash
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
uv pip install -e .
```

3. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your Supabase credentials
```

### Using pip (Alternative)

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## 🏃‍♂️ Running the Application

### Development Mode
```bash
python -m app.main
```

### Using Uvicorn Directly
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Using uv run (Recommended)
```bash
uv run python -m app.main
```

Or with uvicorn:
```bash
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## 🧪 Testing

### Run the test suite:
```bash
uv run pytest
```

### Test Supabase integration:
```bash
uv run python scripts/test_supabase.py
```

### Test authentication flow:
```bash
uv run python scripts/test_auth.py
```

## 📚 API Endpoints

### Public Endpoints (No Authentication Required)
- `GET /` - API information
- `GET /api/v1/health` - Health check
- `GET /api/v1/health/detailed` - Detailed health check
- `POST /api/v1/auth/signup` - User registration
- `POST /api/v1/auth/login` - User login
- `POST /api/v1/auth/forgot-password` - Password reset request

### Protected Endpoints (Authentication Required)
All betting endpoints require a valid Supabase JWT token in the Authorization header.

#### Authentication Endpoints
- `GET /api/v1/auth/me` - Get current user information
- `POST /api/v1/auth/logout` - Logout user
- `POST /api/v1/auth/refresh` - Refresh access token
- `POST /api/v1/auth/reset-password` - Reset password with token

#### Betting Endpoints
- `GET /api/v1/betting/games` - Get all games (with optional filtering)
- `GET /api/v1/betting/games/{game_id}` - Get specific game
- `GET /api/v1/betting/games/{game_id}/analysis` - Get game analysis
- `GET /api/v1/betting/games/trending` - Get trending games

## 🔐 Authentication

This API uses Supabase JWT authentication with a complete auth flow:

### Authentication Flow
1. **Signup**: Create new user account
2. **Login**: Authenticate and get access/refresh tokens
3. **Access**: Use access token for protected endpoints
4. **Refresh**: Use refresh token to get new access token
5. **Logout**: Invalidate session

### React Frontend Integration

In your React app, use the Supabase client:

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

// Make authenticated requests to your FastAPI backend
const { data: { session } } = await supabase.auth.getSession()
const response = await fetch('http://localhost:8000/api/v1/betting/games', {
  headers: {
    'Authorization': `Bearer ${session.access_token}`,
    'Content-Type': 'application/json'
  }
})
```

## 🔧 Development

The application will be available at:
- API: http://localhost:8000
- Interactive Documentation: http://localhost:8000/docs
- Alternative Documentation: http://localhost:8000/redoc

## 🏛️ Architecture Features

- **Modular Design**: Separated concerns with clear module boundaries
- **Dependency Injection**: Service layer pattern for business logic
- **Structured Logging**: Comprehensive logging with configurable levels
- **Error Handling**: Global exception handlers with proper HTTP status codes
- **Input Validation**: Pydantic models for request/response validation
- **Security**: Complete Supabase JWT authentication system
- **Testing**: Pytest setup with fixtures and test structure
- **Configuration**: Environment-based settings with Pydantic validation

## 📖 Documentation

- [Authentication Guide](AUTHENTICATION_GUIDE.md) - Complete auth flow documentation
- [Supabase Setup Guide](SUPABASE_SETUP.md) - Supabase integration guide

## 🚀 Quick Start

1. **Set up Supabase project** and update `.env`
2. **Start the application**: `uv run python -m app.main`
3. **Test authentication**: `uv run python scripts/test_auth.py`
4. **Build your React frontend** with Supabase client
5. **Integrate frontend and backend** using the authentication flow
