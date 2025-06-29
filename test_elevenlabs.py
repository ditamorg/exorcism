#!/usr/bin/env python3
"""
Test script for ElevenLabs integration
"""

import os
from dotenv import load_dotenv
from elevenlabs import ElevenLabs, VoiceSettings

# Load environment variables
load_dotenv()

def test_elevenlabs():
    """Test ElevenLabs TTS functionality"""
    
    # Get API key
    api_key = os.getenv('ELEVENLABS_API_KEY')
    if not api_key:
        print("❌ ELEVENLABS_API_KEY not found in environment variables")
        print("💡 Please add your ElevenLabs API key to the .env file")
        return False
    
    try:
        # Initialize client
        client = ElevenLabs(api_key=api_key)
        print("✅ ElevenLabs client initialized successfully")
        
        # Test different character voices with horror effects
        test_voices = {
            'exorcist': {
                'text': "[commanding] [serious] By the power vested in me, I command thee to reveal thy true nature!",
                'voice_id': 'pNInz6obpgDQGcFmaJgB',  # Adam
                'settings': VoiceSettings(stability=0.8, similarity_boost=0.85, style=0.3, use_speaker_boost=True)
            },
            'oracle': {
                'text': "[mysterious] [ominous] The spirits whisper of dark secrets hidden within...",
                'voice_id': 'EXAVITQu4vr4xnSDxMaL',  # Bella
                'settings': VoiceSettings(stability=0.7, similarity_boost=0.8, style=0.5, use_speaker_boost=True)
            },
            'spirit': {
                'text': "[evil] [whisper] You cannot banish what you do not understand, mortal...",
                'voice_id': 'vfaqCOvlrKi4Zp7C2IAm',  # Custom voice for model/spirit
                'settings': VoiceSettings(stability=0.4, similarity_boost=0.6, style=0.7, use_speaker_boost=True)
            }
        }
        
        # Generate audio for each character type
        for character, config in test_voices.items():
            print(f"🎭 Generating {character} voice...")
            audio_generator = client.text_to_speech.convert(
                voice_id=config['voice_id'],
                text=config['text'],
                voice_settings=config['settings'],
                model_id="eleven_multilingual_v2"
            )
            
            # Convert generator to bytes
            audio_bytes = b"".join(audio_generator)
            
            # Save test audio file
            filename = f"test_audio_{character}.mp3"
            with open(filename, "wb") as f:
                f.write(audio_bytes)
            
            print(f"✅ {character.title()} audio generated! ({len(audio_bytes)} bytes) -> {filename}")
        
        print("🎉 All character voices generated successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

def test_single_voice():
    """Test a single voice for quick verification"""
    api_key = os.getenv('ELEVENLABS_API_KEY')
    if not api_key:
        print("❌ ELEVENLABS_API_KEY not found")
        return False
    
    try:
        client = ElevenLabs(api_key=api_key)
        
        # Simple test
        test_text = "[commanding] Greetings, mortal. The exorcism ritual begins now."
        voice_settings = VoiceSettings(stability=0.8, similarity_boost=0.85, style=0.3, use_speaker_boost=True)
        
        print("🎭 Generating simple test audio...")
        audio_generator = client.text_to_speech.convert(
            voice_id="pNInz6obpgDQGcFmaJgB",  # Adam voice
            text=test_text,
            voice_settings=voice_settings,
            model_id="eleven_multilingual_v2"
        )
        
        # Convert generator to bytes
        audio_bytes = b"".join(audio_generator)
        
        # Save test audio file
        with open("test_audio_output.mp3", "wb") as f:
            f.write(audio_bytes)
        
        print(f"✅ Audio generated successfully! ({len(audio_bytes)} bytes)")
        print("📁 Saved as test_audio_output.mp3")
        return True
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

if __name__ == "__main__":
    print("🔮 Testing ElevenLabs Integration...")
    print("=" * 50)
    
    success = test_elevenlabs()
    
    print("=" * 50)
    if success:
        print("🎉 ElevenLabs integration test PASSED!")
    else:
        print("💥 ElevenLabs integration test FAILED!")
