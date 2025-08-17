#!/usr/bin/env python3
"""
Test script for authentication endpoints.
Run this to test the complete auth flow.
"""

import asyncio
import sys
from pathlib import Path

# Add the app directory to the Python path
sys.path.insert(0, str(Path(__file__).parent.parent))

import httpx
from app.core.config import settings

BASE_URL = "http://localhost:8000"
API_BASE = f"{BASE_URL}/api/v1"

async def test_auth_flow():
    """Test the complete authentication flow."""
    print("🚀 Testing Authentication Flow")
    print("=" * 50)
    
    async with httpx.AsyncClient() as client:
        
        # Test 1: Health check (should work)
        print("\n1. Testing health endpoint...")
        response = await client.get(f"{API_BASE}/health/")
        if response.status_code == 200:
            print("✅ Health endpoint working")
        else:
            print(f"❌ Health endpoint failed: {response.status_code}")
            return
        
        # Test 2: Signup
        print("\n2. Testing user signup...")
        signup_data = {
            "email": "test@example.com",
            "password": "testpassword123",
            "username": "testuser"
        }
        
        response = await client.post(f"{API_BASE}/auth/signup", json=signup_data)
        if response.status_code == 200:
            print("✅ Signup successful")
            signup_response = response.json()
            access_token = signup_response["session"]["access_token"]
            refresh_token = signup_response["session"]["refresh_token"]
        else:
            print(f"❌ Signup failed: {response.status_code}")
            print(f"Response: {response.text}")
            return
        
        # Test 3: Login
        print("\n3. Testing user login...")
        login_data = {
            "email": "test@example.com",
            "password": "testpassword123"
        }
        
        response = await client.post(f"{API_BASE}/auth/login", json=login_data)
        if response.status_code == 200:
            print("✅ Login successful")
            login_response = response.json()
            access_token = login_response["session"]["access_token"]
        else:
            print(f"❌ Login failed: {response.status_code}")
            print(f"Response: {response.text}")
            return
        
        # Test 4: Get user info (authenticated)
        print("\n4. Testing get user info...")
        headers = {"Authorization": f"Bearer {access_token}"}
        response = await client.get(f"{API_BASE}/auth/me", headers=headers)
        if response.status_code == 200:
            print("✅ Get user info successful")
            user_info = response.json()
            print(f"   User: {user_info['username']} ({user_info['email']})")
        else:
            print(f"❌ Get user info failed: {response.status_code}")
            print(f"Response: {response.text}")
            return
        
        # Test 5: Access protected endpoint
        print("\n5. Testing protected endpoint...")
        response = await client.get(f"{API_BASE}/betting/games", headers=headers)
        if response.status_code == 200:
            print("✅ Protected endpoint accessible")
            games = response.json()
            print(f"   Retrieved {len(games)} games")
        else:
            print(f"❌ Protected endpoint failed: {response.status_code}")
            print(f"Response: {response.text}")
            return
        
        # Test 6: Refresh token
        print("\n6. Testing token refresh...")
        refresh_data = {"refresh_token": refresh_token}
        response = await client.post(f"{API_BASE}/auth/refresh", json=refresh_data)
        if response.status_code == 200:
            print("✅ Token refresh successful")
        else:
            print(f"❌ Token refresh failed: {response.status_code}")
            print(f"Response: {response.text}")
        
        # Test 7: Logout
        print("\n7. Testing logout...")
        response = await client.post(f"{API_BASE}/auth/logout", headers=headers)
        if response.status_code == 200:
            print("✅ Logout successful")
        else:
            print(f"❌ Logout failed: {response.status_code}")
            print(f"Response: {response.text}")
        
        # Test 8: Access protected endpoint after logout (should fail)
        print("\n8. Testing access after logout...")
        response = await client.get(f"{API_BASE}/betting/games", headers=headers)
        if response.status_code == 401:
            print("✅ Properly rejected after logout")
        else:
            print(f"❌ Unexpected response after logout: {response.status_code}")
        
        print("\n" + "=" * 50)
        print("🎉 Authentication flow test completed!")

async def test_password_reset():
    """Test password reset flow."""
    print("\n🔄 Testing Password Reset Flow")
    print("=" * 50)
    
    async with httpx.AsyncClient() as client:
        
        # Test forgot password
        print("\n1. Testing forgot password...")
        forgot_data = {"email": "test@example.com"}
        response = await client.post(f"{API_BASE}/auth/forgot-password", json=forgot_data)
        if response.status_code == 200:
            print("✅ Forgot password request successful")
        else:
            print(f"❌ Forgot password failed: {response.status_code}")
            print(f"Response: {response.text}")

async def main():
    """Main test function."""
    print("Starting authentication tests...")
    
    try:
        await test_auth_flow()
        await test_password_reset()
    except Exception as e:
        print(f"❌ Test failed with error: {e}")

if __name__ == "__main__":
    asyncio.run(main())
