# Supabase Integration Setup Guide

## 🚀 Getting Started

### 1. Create Supabase Project

1. Go to [https://supabase.com](https://supabase.com)
2. Create a new project
3. Note down your project URL and API keys

### 2. Configure Environment Variables

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` with your Supabase credentials:
   ```env
   SUPABASE_URL=https://your-project-id.supabase.co
   SUPABASE_ANON_KEY=your-anon-key-here
   SUPABASE_SERVICE_ROLE_KEY=your-service-role-key-here
   ```

### 3. Test the Integration

Run the test script to verify your setup:
```bash
uv run python scripts/test_supabase.py
```

### 4. Test Authentication

Once configured, you can test authentication:

```bash
# Test without auth (should fail)
curl http://localhost:8000/api/v1/betting/games

# Test with invalid token (should fail)
curl -H "Authorization: Bearer invalid-token" http://localhost:8000/api/v1/betting/games

# Test health endpoint (should work)
curl http://localhost:8000/api/v1/health/
```

## 🔧 Development Workflow

### Current Status
- ✅ FastAPI backend with Supabase auth ready
- ✅ All endpoints protected (except health)
- ✅ JWT verification working
- ⏳ React frontend integration pending

### Next Steps
1. **Set up Supabase project** and update `.env`
2. **Test authentication** with real tokens
3. **Add database tables** in Supabase for real data
4. **Build React frontend** with Supabase client
5. **Replace mock data** with real database queries

## 📚 API Testing

### Public Endpoints
```bash
# Health check
curl http://localhost:8000/api/v1/health/

# API info
curl http://localhost:8000/
```

### Protected Endpoints (require auth)
```bash
# Get games (requires valid JWT)
curl -H "Authorization: Bearer <your-jwt-token>" http://localhost:8000/api/v1/betting/games

# Get user info
curl -H "Authorization: Bearer <your-jwt-token>" http://localhost:8000/api/v1/auth/me
```

## 🛠️ Troubleshooting

### Common Issues

1. **"Not authenticated" errors**
   - Make sure you're sending a valid JWT token
   - Check that the token is from your Supabase project

2. **"Could not validate credentials" errors**
   - Token might be expired or malformed
   - Verify your Supabase configuration

3. **Connection errors**
   - Check your Supabase URL and API keys
   - Ensure your `.env` file is properly configured

### Debug Mode

Enable debug logging by setting in `.env`:
```env
LOG_LEVEL=DEBUG
```
