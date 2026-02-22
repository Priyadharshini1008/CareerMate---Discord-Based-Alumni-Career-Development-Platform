"""
Test script to verify bot setup and MongoDB connection
"""
import os
import sys
from dotenv import load_dotenv
from database import MongoDBHandler
from rag import RAGHandler

def test_setup():
    """Test MongoDB and RAG setup"""
    load_dotenv()
    
    print("\n" + "="*60)
    print("CareerMate Alumni Assistant - Setup Test")
    print("="*60 + "\n")
    
    # Check environment variables
    print("1. Checking Environment Variables...")
    required_vars = ["DISCORD_TOKEN", "MONGODB_URI", "MONGODB_DB_NAME", "MONGODB_COLLECTION_NAME"]
    
    missing_vars = []
    for var in required_vars:
        value = os.getenv(var)
        if value:
            # Mask sensitive values
            display_value = value[:10] + "***" if len(value) > 10 else value
            print(f"   ✓ {var}: {display_value}")
        else:
            print(f"   ✗ {var}: NOT SET")
            missing_vars.append(var)
    
    if missing_vars:
        print(f"\n❌ Missing variables: {', '.join(missing_vars)}")
        print("   Please configure .env file")
        return False
    
    print("\n✓ All environment variables set\n")
    
    # Test MongoDB connection
    print("2. Testing MongoDB Connection...")
    try:
        mongodb_uri = os.getenv("MONGODB_URI")
        db_name = os.getenv("MONGODB_DB_NAME", "alumni_database")
        collection_name = os.getenv("MONGODB_COLLECTION_NAME", "alumni")
        
        db_handler = MongoDBHandler(mongodb_uri, db_name, collection_name)
        print("   ✓ MongoDB connection successful\n")
        
        # Test basic query
        print("3. Testing Database Query...")
        all_alumni = db_handler.get_all_alumni()
        print(f"   ✓ Found {len(all_alumni)} alumni in database\n")
        
        # Show sample data
        if all_alumni:
            print("4. Sample Alumni Record:")
            sample = all_alumni[0]
            print(f"   Name: {sample.get('name', 'N/A')}")
            print(f"   Department: {sample.get('department', 'N/A')}")
            print(f"   Batch: {sample.get('batch', 'N/A')}")
            print(f"   Domain: {sample.get('domain', 'N/A')}")
            print(f"   Email: {sample.get('email', 'N/A')}")
            print(f"   Company: {sample.get('company', 'N/A')}\n")
        
        # Test RAG
        print("5. Testing RAG Handler...")
        rag_handler = RAGHandler(db_handler)
        
        test_queries = [
            "List alumni in CSE department",
            "Show all alumni from 2024 batch",
            "Who are the data scientists"
        ]
        
        for query in test_queries:
            results = rag_handler.search_alumni(query)
            print(f"   Query: '{query}'")
            print(f"   Results: {len(results)} alumni found")
        
        print("\n✓ RAG Handler working correctly\n")
        
        db_handler.close()
        print("="*60)
        print("✓ All tests passed! Bot is ready to run.")
        print("="*60 + "\n")
        print("Start the bot with: python bot.py\n")
        
        return True
    
    except Exception as e:
        print(f"   ✗ Error: {e}\n")
        print("❌ Setup test failed")
        return False


if __name__ == "__main__":
    success = test_setup()
    sys.exit(0 if success else 1)
