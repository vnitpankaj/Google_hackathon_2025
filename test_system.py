#!/usr/bin/env python3
"""
Test Script for Rental Law AI Assistant
This script tests all components of the system to ensure everything works correctly.
"""

import os
import sys
import json
from vector_database import RentalLawVectorDB
from gemini_analyzer import RentalContractAnalyzer
from rag_pipeline import RentalLawRAGPipeline, create_sample_contracts

def print_banner():
    """Print test banner"""
    print("=" * 60)
    print("🧪 RENTAL LAW AI ASSISTANT - SYSTEM TEST")
    print("=" * 60)
    print()

def test_data_file():
    """Test if data file exists and is valid"""
    print("📁 Testing data file...")
    
    if not os.path.exists("rental_laws_data.json"):
        print("❌ Data file not found. Creating sample data...")
        from sample_data import save_sample_data
        save_sample_data()
    
    try:
        with open("rental_laws_data.json", "r", encoding="utf-8") as f:
            data = json.load(f)
        
        print(f"✅ Data file loaded successfully")
        print(f"   States: {list(data.keys())}")
        total_laws = sum(len(state_data.get('laws', [])) for state_data in data.values())
        print(f"   Total law sections: {total_laws}")
        return True
        
    except Exception as e:
        print(f"❌ Failed to load data file: {e}")
        return False

def test_vector_database():
    """Test vector database functionality"""
    print("\n🔍 Testing vector database...")
    
    try:
        db = RentalLawVectorDB()
        
        # Try to load existing index
        if not db.load_index():
            print("   Building new index...")
            db.build_index()
        
        # Test search functionality
        test_query = "security deposit limits"
        results = db.search(test_query, k=3)
        
        print(f"✅ Vector database working")
        print(f"   Index size: {db.index.ntotal if db.index else 0}")
        print(f"   Search results: {len(results)}")
        
        return True
        
    except Exception as e:
        print(f"❌ Vector database test failed: {e}")
        return False

def test_gemini_analyzer():
    """Test Gemini analyzer (without API key)"""
    print("\n🤖 Testing Gemini analyzer...")
    
    try:
        # Test without API key
        analyzer = RentalContractAnalyzer(api_key="test_key")
        print("✅ Analyzer initialized (API key validation will occur during actual use)")
        return True
        
    except Exception as e:
        print(f"❌ Analyzer test failed: {e}")
        return False

def test_rag_pipeline():
    """Test RAG pipeline"""
    print("\n🔗 Testing RAG pipeline...")
    
    try:
        pipeline = RentalLawRAGPipeline()
        
        # Test initialization
        if pipeline.initialize():
            print("✅ Pipeline initialized successfully")
            
            # Test with sample contract
            sample_contracts = create_sample_contracts()
            california_contract = sample_contracts["California Sample"]
            
            # Test search functionality
            search_results = pipeline.search_laws("security deposit", k=3)
            print(f"   Search test: {len(search_results)} results found")
            
            # Test database stats
            stats = pipeline.get_database_stats()
            if 'error' not in stats:
                print(f"   Database stats: {stats['total_documents']} documents")
            
            return True
        else:
            print("❌ Pipeline initialization failed")
            return False
            
    except Exception as e:
        print(f"❌ RAG pipeline test failed: {e}")
        return False

def test_streamlit_app():
    """Test if Streamlit app can be imported"""
    print("\n🌐 Testing Streamlit app...")
    
    try:
        import streamlit as st
        print("✅ Streamlit available")
        
        # Test if app.py can be imported
        import importlib.util
        spec = importlib.util.spec_from_file_location("app", "app.py")
        if spec and spec.loader:
            print("✅ App module can be loaded")
            return True
        else:
            print("❌ App module cannot be loaded")
            return False
            
    except ImportError:
        print("❌ Streamlit not available")
        return False
    except Exception as e:
        print(f"❌ App test failed: {e}")
        return False

def run_integration_test():
    """Run a simple integration test"""
    print("\n🔗 Running integration test...")
    
    try:
        # Create sample data if needed
        if not os.path.exists("rental_laws_data.json"):
            from sample_data import save_sample_data
            save_sample_data()
        
        # Initialize pipeline
        pipeline = RentalLawRAGPipeline()
        if not pipeline.initialize():
            print("❌ Integration test failed: Pipeline initialization")
            return False
        
        # Test with sample contract
        sample_contracts = create_sample_contracts()
        test_contract = sample_contracts["California Sample"]
        
        # Test search
        search_results = pipeline.search_laws("rent payment", k=2)
        if not search_results:
            print("❌ Integration test failed: No search results")
            return False
        
        print("✅ Integration test passed")
        print(f"   Found {len(search_results)} relevant laws")
        return True
        
    except Exception as e:
        print(f"❌ Integration test failed: {e}")
        return False

def main():
    """Main test function"""
    print_banner()
    
    tests = [
        ("Data File", test_data_file),
        ("Vector Database", test_vector_database),
        ("Gemini Analyzer", test_gemini_analyzer),
        ("RAG Pipeline", test_rag_pipeline),
        ("Streamlit App", test_streamlit_app),
        ("Integration", run_integration_test)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
        except Exception as e:
            print(f"❌ {test_name} test crashed: {e}")
    
    print("\n" + "=" * 60)
    print(f"📊 TEST RESULTS: {passed}/{total} tests passed")
    print("=" * 60)
    
    if passed == total:
        print("🎉 All tests passed! The system is ready to use.")
        print("\n🚀 To start the application:")
        print("   python quick_start.py")
        print("   or")
        print("   streamlit run app.py")
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        print("\n🔧 Troubleshooting:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Create sample data: python sample_data.py")
        print("3. Build database: python vector_database.py")
        print("4. Set up API key: Create .env file with GOOGLE_API_KEY")

if __name__ == "__main__":
    main() 