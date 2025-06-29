#!/usr/bin/env python3
"""
Streamlit app for testing ElevenLabs integration
"""

import streamlit as st
import os
from dotenv import load_dotenv
from elevenlabs import ElevenLabs, VoiceSettings
import time

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="🎭 ElevenLabs Test",
    page_icon="🎭",
    layout="wide"
)

st.title("🎭 ElevenLabs Integration Test")
st.markdown("Test ElevenLabs TTS functionality with Streamlit")

# API Key input
st.sidebar.header("🔑 Configuration")
api_key = st.sidebar.text_input(
    "ElevenLabs API Key",
    type="password",
    value=os.getenv('ELEVENLABS_API_KEY', ''),
    help="Enter your ElevenLabs API key"
)

if api_key:
    os.environ['ELEVENLABS_API_KEY'] = api_key

# Test configuration
test_voices = {
    'exorcist': {
        'text': "[commanding] [serious] By the power vested in me, I command thee to reveal thy true nature!",
        'voice_id': '2gPFXx8pN3Avh27Dw5Ma',  # Your custom exorcist voice
        'settings': VoiceSettings(stability=0.8, similarity_boost=0.85, style=0.3, use_speaker_boost=True),
        'icon': '🕯️',
        'description': 'Deep, authoritative voice for the exorcist'
    },
    'oracle': {
        'text': "[mysterious] [ominous] The spirits whisper of dark secrets hidden within...",
        'voice_id': 'EXAVITQu4vr4xnSDxMaL',  # Bella
        'settings': VoiceSettings(stability=0.7, similarity_boost=0.8, style=0.5, use_speaker_boost=True),
        'icon': '🔮',
        'description': 'Mystical, wise female voice for the oracle'
    },
    'demon': {
        'text': "[evil] [demonic] You cannot banish what you do not understand, mortal...",
        'voice_id': 'vfaqCOvlrKi4Zp7C2IAm',  # Custom demon voice
        'settings': VoiceSettings(stability=0.4, similarity_boost=0.6, style=0.7, use_speaker_boost=True),
        'icon': '😈',
        'description': 'Dark, demonic voice for possessed models'
    }
}

# Main interface
col1, col2 = st.columns([2, 1])

with col1:
    st.header("🎭 Voice Tests")
    
    if not api_key:
        st.warning("⚠️ Please enter your ElevenLabs API key in the sidebar")
        st.info("💡 Get your API key from https://elevenlabs.io/")
    else:
        # Test all voices button
        if st.button("🎉 Test All Voices", type="primary"):
            st.info("🔍 Testing all character voices...")
            
            try:
                # Initialize client
                client = ElevenLabs(api_key=api_key)
                st.success("✅ ElevenLabs client initialized successfully")
                
                # Test each voice
                for character, config in test_voices.items():
                    with st.expander(f"{config['icon']} Testing {character.title()} Voice", expanded=True):
                        st.info(f"🎭 Generating {character} voice...")
                        st.write(f"**Text:** {config['text']}")
                        st.write(f"**Voice ID:** {config['voice_id']}")
                        st.write(f"**Description:** {config['description']}")
                        
                        try:
                            # Generate audio
                            audio_generator = client.text_to_speech.convert(
                                voice_id=config['voice_id'],
                                text=config['text'],
                                voice_settings=config['settings'],
                                model_id="eleven_multilingual_v2"
                            )
                            
                            # Convert generator to bytes
                            audio_bytes = b"".join(audio_generator)
                            
                            st.success(f"✅ {character.title()} audio generated! ({len(audio_bytes)} bytes)")
                            
                            # Play audio in Streamlit
                            st.audio(audio_bytes, format='audio/mpeg')
                            
                            # Download button
                            st.download_button(
                                label=f"📥 Download {character.title()} Audio",
                                data=audio_bytes,
                                file_name=f"test_audio_{character}_{int(time.time())}.mp3",
                                mime="audio/mpeg",
                                key=f"download_{character}"
                            )
                            
                        except Exception as voice_error:
                            st.error(f"❌ Error generating {character} voice: {str(voice_error)}")
                
                st.success("🎉 All voice tests completed!")
                
            except Exception as e:
                st.error(f"❌ Error initializing ElevenLabs client: {str(e)}")
        
        st.markdown("---")
        
        # Individual voice tests
        st.subheader("🎯 Individual Voice Tests")
        
        for character, config in test_voices.items():
            if st.button(f"{config['icon']} Test {character.title()} Voice", key=f"individual_{character}"):
                with st.spinner(f"Generating {character} voice..."):
                    try:
                        # Initialize client
                        client = ElevenLabs(api_key=api_key)
                        
                        # Generate audio
                        audio_generator = client.text_to_speech.convert(
                            voice_id=config['voice_id'],
                            text=config['text'],
                            voice_settings=config['settings'],
                            model_id="eleven_multilingual_v2"
                        )
                        
                        # Convert generator to bytes
                        audio_bytes = b"".join(audio_generator)
                        
                        st.success(f"✅ {character.title()} audio generated! ({len(audio_bytes)} bytes)")
                        st.write(f"**Text:** {config['text']}")
                        
                        # Play audio
                        st.audio(audio_bytes, format='audio/mpeg')
                        
                        # Download button
                        st.download_button(
                            label=f"📥 Download {character.title()} Audio",
                            data=audio_bytes,
                            file_name=f"test_audio_{character}_{int(time.time())}.mp3",
                            mime="audio/mpeg",
                            key=f"download_individual_{character}"
                        )
                        
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")

with col2:
    st.header("📊 Test Results")
    
    # API Key status
    if api_key:
        st.success("🔑 API Key: ✅ Provided")
    else:
        st.error("🔑 API Key: ❌ Missing")
    
    # Voice configuration display
    st.subheader("🎭 Voice Configuration")
    for character, config in test_voices.items():
        with st.expander(f"{config['icon']} {character.title()}", expanded=False):
            st.write(f"**Voice ID:** `{config['voice_id']}`")
            st.write(f"**Description:** {config['description']}")
            st.write(f"**Settings:**")
            st.write(f"- Stability: {config['settings'].stability}")
            st.write(f"- Similarity: {config['settings'].similarity_boost}")
            st.write(f"- Style: {config['settings'].style}")
            st.write(f"- Speaker Boost: {config['settings'].use_speaker_boost}")

# Footer
st.markdown("---")
st.markdown("### 💡 Instructions")
st.markdown("""
1. **Enter your ElevenLabs API key** in the sidebar
2. **Click "Test All Voices"** to test all character voices at once
3. **Or click individual voice buttons** to test one at a time
4. **Listen to the generated audio** using the built-in player
5. **Download audio files** if needed for external testing

**Note:** Make sure your ElevenLabs account has access to the voice IDs being tested.
""")

st.markdown("### 🔧 Troubleshooting")
st.markdown("""
- **401 Unauthorized:** Check your API key
- **Voice not found:** Voice ID may not exist in your account
- **Audio not playing:** Try downloading and playing externally
- **Rate limits:** Wait a moment between requests
""")
