import streamlit as st
import os
from elevenlabs import ElevenLabs, VoiceSettings
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

st.title("🔍 Simple Audio Test")

# Test basic button functionality
if st.button("🔴 Test Button (No Audio)"):
    st.success("✅ Button works! This message proves the button is functional.")
    st.info("🔍 If you see this message, buttons are working in your Streamlit.")

st.markdown("---")

# Test ElevenLabs audio
if st.button("🎭 Test ElevenLabs Audio"):
    st.info("🔍 Button clicked! Starting test...")
    
    # Get API key
    api_key = os.getenv('ELEVENLABS_API_KEY', '')
    st.info(f"🔍 API key found: {'Yes' if api_key else 'No'}")
    
    if not api_key:
        st.error("❌ No ElevenLabs API key found!")
        st.info("💡 Add ELEVENLABS_API_KEY to your .env file")
    else:
        try:
            st.info("🔍 Initializing client...")
            client = ElevenLabs(api_key=api_key)
            st.success("✅ Client initialized!")
            
            st.info("🔍 Generating audio...")
            audio_generator = client.text_to_speech.convert(
                voice_id="EXAVITQu4vr4xnSDxMaL",  # Bella
                text="Hello, this is a test.",
                voice_settings=VoiceSettings(stability=0.75, similarity_boost=0.8),
                model_id="eleven_multilingual_v2"
            )
            
            st.info("🔍 Converting to bytes...")
            audio_bytes = b"".join(audio_generator)
            
            st.success(f"✅ Audio generated! {len(audio_bytes)} bytes")
            
            # Try to play audio
            st.audio(audio_bytes, format='audio/mpeg')
            st.info("🔍 Audio widget created above ↑")
            
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")

st.markdown("---")
st.info("💡 Run this test with: streamlit run test_simple_audio.py")
