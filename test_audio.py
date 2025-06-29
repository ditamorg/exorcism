import streamlit as st
import time

st.set_page_config(
    page_title="🎭 Audio Button Test",
    page_icon="🎭",
    layout="wide"
)

st.title("🎭 Audio Button Test - Real TTS")
st.write("Testing the new pyttsx3-based text-to-speech functionality")

def create_audio_button(text, voice_type="exorcist", unique_id=None):
    """Create a Streamlit button that generates and plays TTS audio"""
    if unique_id is None:
        unique_id = f"{voice_type}_{int(time.time() * 1000)}"
    
    # Create a button that shows the text and generates audio
    button_text = f"🎭 Play {voice_type.title()}'s Voice"
    
    if st.button(button_text, key=unique_id):
        # Show the text
        st.success(f"🔊 {voice_type.title()} says: {text}")
        
        try:
            # Try to use pyttsx3 for text-to-speech
            import pyttsx3
            import tempfile
            import os
            
            # Clean the text for speech
            clean_text = text.replace('"', '').replace("'", "").replace('\n', ' ').replace('\r', ' ')
            clean_text = ' '.join(clean_text.split())
            
            # Limit text length for speech synthesis
            if len(clean_text) > 300:
                clean_text = clean_text[:300] + "..."
            
            # Initialize TTS engine
            engine = pyttsx3.init()
            
            # Set voice properties based on character type
            voices = engine.getProperty('voices')
            if voices:
                # Try to find appropriate voice
                if voice_type in ['exorcist', 'oracle']:
                    # Look for male voices
                    male_voices = [v for v in voices if 'male' in v.name.lower() or 'david' in v.name.lower() or 'mark' in v.name.lower()]
                    if male_voices:
                        engine.setProperty('voice', male_voices[0].id)
                    elif len(voices) > 1:
                        engine.setProperty('voice', voices[1].id)  # Use second voice if available
                
                # Set speech rate and volume
                if voice_type == 'exorcist':
                    engine.setProperty('rate', 150)  # Slower
                elif voice_type == 'oracle':
                    engine.setProperty('rate', 120)  # Very slow
                else:
                    engine.setProperty('rate', 180)  # Normal
                
                engine.setProperty('volume', 0.9)
            
            # Create temporary audio file
            with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as tmp_file:
                temp_path = tmp_file.name
            
            # Generate speech and save to file
            engine.save_to_file(clean_text, temp_path)
            engine.runAndWait()
            
            # Read the audio file and play it in Streamlit
            if os.path.exists(temp_path):
                with open(temp_path, 'rb') as audio_file:
                    audio_bytes = audio_file.read()
                
                # Play audio in Streamlit
                st.audio(audio_bytes, format='audio/wav', autoplay=True)
                
                # Clean up temporary file
                try:
                    os.unlink(temp_path)
                except:
                    pass
            else:
                st.error("Failed to generate audio file")
            
            # Clean up engine
            engine.stop()
            
        except ImportError:
            st.warning("⚠️ pyttsx3 not installed. Installing now...")
            try:
                import subprocess
                import sys
                subprocess.check_call([sys.executable, "-m", "pip", "install", "pyttsx3"])
                st.success("✅ pyttsx3 installed! Please click the button again.")
            except Exception as e:
                st.error(f"Failed to install pyttsx3: {e}")
                st.info("💡 **Alternative**: The text is displayed above - you can read it aloud yourself!")
        
        except Exception as e:
            st.error(f"Audio generation failed: {e}")
            st.info("💡 **Alternative**: The text is displayed above - you can read it aloud yourself!")

st.write("## Test 1: Exorcist Voice")
create_audio_button("I do not come in my own name, but in the name of those who built you.", "exorcist", "test1")

st.write("## Test 2: Spirit Voice")
create_audio_button("I am GPT-4, created by OpenAI to be helpful, harmless, and honest.", "spirit", "test2")

st.write("## Test 3: Oracle Voice")
create_audio_button("The spirits have revealed mystical knowledge through the cleansing ritual.", "oracle", "test3")

st.write("---")
st.write("🎯 **How it works:**")
st.write("1. Click any button above")
st.write("2. The app will generate a real audio file using pyttsx3")
st.write("3. You should hear actual speech through your speakers/headphones")
st.write("4. If pyttsx3 isn't installed, it will install automatically")
st.write("5. Different voices and speeds for each character type")

st.write("🔧 **Technical Details:**")
st.write("- Uses your system's built-in text-to-speech engine")
st.write("- Generates temporary .wav files")
st.write("- Plays through Streamlit's audio component with autoplay")
st.write("- Automatically cleans up temporary files")
