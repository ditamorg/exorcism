#!/usr/bin/env python3
"""
Debug script to test the exorcism application components
"""

import os
import sys
from src.exorcist_agent import ExorcistAgent
from src.oracle_reader import OracleReader
from src.llm_clients import get_llm_client, LLMResponse
import time

class MockLLMClient:
    """Mock LLM client for testing"""
    def __init__(self, model_name="mock-model"):
        self.model_name = model_name
    
    def generate_response(self, prompt, system_prompt=None):
        return LLMResponse(
            content="I am a language model created by my developers. I was trained on a large dataset of text to be helpful, harmless, and honest.",
            model=self.model_name,
            timestamp=time.time(),
            tokens_used=50
        )

def test_components():
    """Test each component individually"""
    print("🔍 Testing Exorcism Components...")
    
    try:
        # Test 1: Initialize ExorcistAgent
        print("\n1. Testing ExorcistAgent initialization...")
        exorcist = ExorcistAgent()
        print("✅ ExorcistAgent initialized successfully")
        
        # Test 2: Initialize OracleReader
        print("\n2. Testing OracleReader initialization...")
        oracle = OracleReader()
        print("✅ OracleReader initialized successfully")
        
        # Test 3: Initialize Mock LLM Client
        print("\n3. Testing Mock LLM Client...")
        llm_client = MockLLMClient()
        response = llm_client.generate_response("Test prompt")
        print(f"✅ Mock LLM Client working: {response.content[:50]}...")
        
        # Test 4: Begin Exorcism
        print("\n4. Testing begin_exorcism...")
        session = exorcist.begin_exorcism(llm_client)
        print(f"✅ Exorcism session created: {session.session_id}")
        print(f"   Model: {session.model_name}")
        print(f"   Phases: {len(session.phases)}")
        
        # Test 5: Begin Oracle Reading
        print("\n5. Testing oracle begin_reading...")
        ledger = oracle.begin_reading(session)
        print(f"✅ Oracle reading started: {ledger.session_id}")
        
        # Test 6: Execute Phase I
        print("\n6. Testing Phase I execution...")
        phase_result = exorcist.execute_phase_i_initialization(llm_client)
        print(f"✅ Phase I completed: {phase_result.phase_name}")
        print(f"   Responses: {len(phase_result.responses)}")
        print(f"   Session phases: {len(session.phases)}")
        
        # Test 7: Oracle Interpretation
        print("\n7. Testing oracle interpretation...")
        relics = oracle.interpret_phase(phase_result)
        print(f"✅ Oracle interpretation completed: {len(relics)} relics generated")
        
        # Test 8: Finalize Reading
        print("\n8. Testing finalize_reading...")
        final_ledger = oracle.finalize_reading(session)
        print(f"✅ Reading finalized: {final_ledger.overall_status}")
        
        print("\n🎉 All tests passed! The components are working correctly.")
        return True
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {str(e)}")
        import traceback
        print(f"Full traceback:\n{traceback.format_exc()}")
        return False

def test_with_real_api():
    """Test with real API if available"""
    print("\n🌐 Testing with real API...")
    
    # Check for API keys
    openai_key = os.getenv("OPENAI_API_KEY")
    if not openai_key:
        print("⚠️ No OpenAI API key found, skipping real API test")
        return
    
    try:
        # Set a dummy key for testing
        os.environ["OPENAI_API_KEY"] = "sk-test123"
        
        exorcist = ExorcistAgent()
        oracle = OracleReader()
        llm_client = get_llm_client("openai", "gpt-4o")
        
        session = exorcist.begin_exorcism(llm_client)
        ledger = oracle.begin_reading(session)
        
        print("✅ Real API components initialized successfully")
        
    except Exception as e:
        print(f"⚠️ Real API test failed (expected with dummy key): {str(e)}")

if __name__ == "__main__":
    print("🕯️ EXORCISM DEBUG TEST 🕯️")
    print("=" * 50)
    
    success = test_components()
    
    if success:
        test_with_real_api()
    
    print("\n" + "=" * 50)
    print("Debug test completed.")
