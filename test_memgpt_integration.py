#!/usr/bin/env python3
"""
Test script for MemGPT integration with Trinary Consciousness AI
"""

import os
import asyncio
import sys
from datetime import datetime

# Add current directory to path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """Test if all required modules can be imported"""
    print("🧪 Testing imports...")
    
    try:
        from trinary_memgpt_integration import (
            MemGPTTrinarySystem, 
            LettaMemoryManager, 
            TrinaryMemoryContext,
            EnhancedTrinaryAnalyzer
        )
        print("✅ MemGPT integration modules imported successfully")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_environment():
    """Test environment configuration"""
    print("\n🔧 Testing environment configuration...")
    
    # Check API keys
    openai_key = os.getenv("OPENAI_API_KEY")
    letta_key = os.getenv("LETTA_API_KEY")
    
    print(f"OpenAI API Key: {'✅ Configured' if openai_key else '❌ Missing'}")
    print(f"Letta API Key: {'✅ Configured' if letta_key and letta_key != 'your_letta_api_key_here' else '❌ Missing or placeholder'}")
    
    return bool(openai_key)

def test_memory_manager():
    """Test MemGPT memory manager initialization"""
    print("\n🧠 Testing MemGPT memory manager...")
    
    try:
        from trinary_memgpt_integration import LettaMemoryManager
        
        memory_manager = LettaMemoryManager()
        stats = memory_manager.get_memory_stats()
        
        print(f"Memory Manager Status: {stats.get('status', 'unknown')}")
        print(f"System: {stats.get('memory_system', 'unknown')}")
        
        if stats.get('status') == 'active':
            print("✅ MemGPT memory manager initialized successfully")
            return True
        else:
            print("⚠️ MemGPT not available, will use fallback system")
            return False
            
    except Exception as e:
        print(f"❌ Memory manager error: {e}")
        return False

def test_trinary_system():
    """Test the complete trinary system"""
    print("\n🔄 Testing Trinary system...")
    
    try:
        from trinary_memgpt_integration import MemGPTTrinarySystem
        
        system = MemGPTTrinarySystem()
        available = system.is_memgpt_available()
        
        print(f"MemGPT Available: {'✅ Yes' if available else '⚠️ No (fallback mode)'}")
        
        return True
        
    except Exception as e:
        print(f"❌ Trinary system error: {e}")
        return False

async def test_interaction():
    """Test a simple interaction"""
    print("\n💬 Testing interaction processing...")
    
    try:
        from trinary_memgpt_integration import MemGPTTrinarySystem
        
        system = MemGPTTrinarySystem()
        
        # Test interaction
        test_input = "Hello, can you tell me about consciousness?"
        session_id = f"test_session_{int(datetime.now().timestamp())}"
        
        print(f"Processing test input: '{test_input}'")
        
        result = await system.process_interaction(test_input, session_id)
        
        print("✅ Interaction processed successfully")
        print(f"Response length: {len(result.get('response', ''))}")
        print(f"Consciousness level: {result.get('trinary_state', {}).get('consciousness_level', 0):.3f}")
        print(f"Dominant channel: {result.get('trinary_state', {}).get('dominant_channel', 'unknown')}")
        
        return True
        
    except Exception as e:
        print(f"❌ Interaction test error: {e}")
        return False

def test_streamlit_compatibility():
    """Test Streamlit compatibility"""
    print("\n🖥️ Testing Streamlit compatibility...")
    
    try:
        import streamlit as st
        print("✅ Streamlit available")
        
        # Test if enhanced file can be imported
        import trinary_streamlit_memgpt_enhanced
        print("✅ Enhanced Streamlit file can be imported")
        
        return True
        
    except ImportError as e:
        print(f"❌ Streamlit compatibility error: {e}")
        return False

def main():
    """Run all tests"""
    print("🧠 MemGPT Integration Test Suite")
    print("=" * 50)
    
    tests = [
        ("Import Test", test_imports),
        ("Environment Test", test_environment),
        ("Memory Manager Test", test_memory_manager),
        ("Trinary System Test", test_trinary_system),
        ("Interaction Test", test_interaction),
        ("Streamlit Compatibility Test", test_streamlit_compatibility)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            if asyncio.iscoroutinefunction(test_func):
                result = asyncio.run(test_func())
            else:
                result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} failed with exception: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "=" * 50)
    print("📊 Test Results Summary:")
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\nOverall: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! MemGPT integration is ready.")
    elif passed > total // 2:
        print("⚠️ Most tests passed. System should work with some limitations.")
    else:
        print("❌ Multiple test failures. Please check configuration.")
    
    # Instructions
    print("\n📋 Next Steps:")
    if not os.getenv("LETTA_API_KEY") or os.getenv("LETTA_API_KEY") == "your_letta_api_key_here":
        print("1. Get a Letta API key from https://app.letta.com/")
        print("2. Add LETTA_API_KEY to your .env file")
    
    print("3. Install missing dependencies: pip install -r requirements.txt")
    print("4. Run the enhanced Streamlit app: streamlit run trinary_streamlit_memgpt_enhanced.py")

if __name__ == "__main__":
    main()
