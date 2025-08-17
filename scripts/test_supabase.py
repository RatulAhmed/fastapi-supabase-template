#!/usr/bin/env python3
"""
Test script for Supabase integration.
Run this after setting up your .env file with real Supabase credentials.
"""

import asyncio
import os
import sys
from pathlib import Path

# Add the app directory to the Python path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.core.config import settings
from app.core.supabase import get_supabase_client, get_supabase_admin_client

async def test_supabase_connection():
    """Test basic Supabase connection."""
    print("🔍 Testing Supabase connection...")
    
    try:
        # Test client initialization
        client = get_supabase_client()
        admin_client = get_supabase_admin_client()
        
        print(f"✅ Supabase URL: {settings.SUPABASE_URL}")
        print(f"✅ Anon Key configured: {'Yes' if settings.SUPABASE_ANON_KEY != 'your-supabase-anon-key' else 'No'}")
        print(f"✅ Service Role Key configured: {'Yes' if settings.SUPABASE_SERVICE_ROLE_KEY != 'your-supabase-service-role-key' else 'No'}")
        
        # Test basic connection (this will fail if credentials are wrong)
        # You can add more specific tests here once you have real credentials
        
        print("✅ Supabase clients initialized successfully")
        return True
        
    except Exception as e:
        print(f"❌ Error connecting to Supabase: {e}")
        return False

async def test_environment():
    """Test environment configuration."""
    print("\n🔍 Testing environment configuration...")
    
    required_vars = [
        'SUPABASE_URL',
        'SUPABASE_ANON_KEY', 
        'SUPABASE_SERVICE_ROLE_KEY'
    ]
    
    missing_vars = []
    for var in required_vars:
        value = getattr(settings, var, None)
        if not value or value.startswith('your-'):
            missing_vars.append(var)
    
    if missing_vars:
        print(f"❌ Missing or default values for: {', '.join(missing_vars)}")
        print("   Please update your .env file with real Supabase credentials")
        return False
    else:
        print("✅ All environment variables configured")
        return True

async def main():
    """Main test function."""
    print("🚀 Supabase Integration Test")
    print("=" * 40)
    
    env_ok = await test_environment()
    if not env_ok:
        print("\n❌ Environment not properly configured")
        return
    
    connection_ok = await test_supabase_connection()
    
    print("\n" + "=" * 40)
    if connection_ok:
        print("✅ Supabase integration ready!")
        print("\nNext steps:")
        print("1. Test with your React frontend")
        print("2. Add database tables in Supabase")
        print("3. Implement real data instead of mock data")
    else:
        print("❌ Supabase integration needs attention")

if __name__ == "__main__":
    asyncio.run(main())
