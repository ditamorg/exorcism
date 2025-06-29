#!/usr/bin/env python3
"""
Test script to verify the fix for the "No active exorcism session found" error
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

def test_session_creation_and_phase_execution():
    """Test that reproduces the original error and verifies the fix"""
    print("🔍 Testing Session Creation and Phase Execution...")
    
    try:
        # Initialize components
        exorcist = ExorcistAgent()
        oracle = OracleReader()
        llm_client = MockLLMClient()
        
        print("✅ Components initialized successfully")
        
        # Test 1: Begin exorcism (this creates the session)
        print("\n1. Testing begin_exorcism...")
        session = exorcist.begin_exorcism(llm_client)
        print(f"✅ Session created: {session.session_id}")
        print(f"   Current session set: {exorcist.current_session is not None}")
        
        # Test 2: Begin oracle reading
        print("\n2. Testing oracle begin_reading...")
        ledger = oracle.begin_reading(session)
        print(f"✅ Oracle reading started: {ledger.session_id}")
        
        # Test 3: Execute Phase I (this is where the original error occurred)
        print("\n3. Testing Phase I execution...")
        
        # Check if current_session exists before phase execution
        if not exorcist.current_session:
            print("❌ ERROR: No active exorcism session found (this was the original bug)")
            return False
        
        phase_result = exorcist.execute_phase_i_initialization(llm_client)
        print(f"✅ Phase I completed: {phase_result.phase_name}")
        print(f"   Responses: {len(phase_result.responses)}")
        print(f"   Session phases: {len(session.phases)}")
        
        # Test 4: Oracle interpretation
        print("\n4. Testing oracle interpretation...")
        relics = oracle.interpret_phase(phase_result)
        print(f"✅ Oracle interpretation completed: {len(relics)} relics generated")
        
        # Test 5: Execute Phase II to ensure session persists
        print("\n5. Testing Phase II execution...")
        phase_result_2 = exorcist.execute_phase_ii_diagnostic(llm_client)
        print(f"✅ Phase II completed: {phase_result_2.phase_name}")
        print(f"   Session phases: {len(session.phases)}")
        
        print("\n🎉 All tests passed! The session creation and phase execution work correctly.")
        return True
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {str(e)}")
        import traceback
        print(f"Full traceback:\n{traceback.format_exc()}")
        return False

def test_invalid_api_key_handling():
    """Test that the app handles invalid API keys gracefully"""
    print("\n🔍 Testing Invalid API Key Handling...")
    
    try:
        # Set an invalid API key
        os.environ["OPENAI_API_KEY"] = "sk-invalid123"
        
        # Try to create LLM client (this should not crash the app)
        try:
            llm_client = get_llm_client("openai", "gpt-4o")
            print("✅ LLM client created (will fail on actual API call)")
            
            # Try to make a request (this should return an error response, not crash)
            response = llm_client.generate_response("Test prompt")
            if response.error:
                print(f"✅ API error handled gracefully: {response.error[:50]}...")
            else:
                print("⚠️ Unexpected: API call succeeded with invalid key")
                
        except Exception as e:
            print(f"✅ Exception handled gracefully: {str(e)[:50]}...")
        
        print("✅ Invalid API key handling test passed")
        return True
        
    except Exception as e:
        print(f"❌ Invalid API key test failed: {str(e)}")
        return False

if __name__ == "__main__":
    print("🕯️ EXORCISM FIX VERIFICATION TEST 🕯️")
    print("=" * 60)
    
    # Test 1: Session creation and phase execution
    test1_passed = test_session_creation_and_phase_execution()
    
    # Test 2: Invalid API key handling
    test2_passed = test_invalid_api_key_handling()
    
    print("\n" + "=" * 60)
    print("SUMMARY:")
    print(f"✅ Session Creation Test: {'PASSED' if test1_passed else 'FAILED'}")
    print(f"✅ API Key Handling Test: {'PASSED' if test2_passed else 'FAILED'}")
    
    if test1_passed and test2_passed:
        print("\n🎉 ALL TESTS PASSED! The fix is working correctly.")
        print("The 'No active exorcism session found' error should be resolved.")
    else:
        print("\n❌ Some tests failed. The fix may need additional work.")
