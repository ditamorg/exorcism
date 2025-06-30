import streamlit as st
import streamlit.components.v1
import os
import time
import json
from datetime import datetime
from dotenv import load_dotenv
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import base64
from io import BytesIO
import openai
import requests
from elevenlabs import ElevenLabs, VoiceSettings

from src.llm_clients import get_llm_client
from src.exorcist_agent import ExorcistAgent
from src.oracle_reader import OracleReader

# Load environment variables
import pathlib
env_path = pathlib.Path('.') / '.env'
load_dotenv(dotenv_path=env_path)

# Debug: Check if environment variables are loaded
if __name__ == "__main__":
    print("🔍 Debug: Environment variables loaded:")
    print(f"   .env file path: {env_path.absolute()}")
    print(f"   .env file exists: {'✅ Yes' if env_path.exists() else '❌ No'}")
    openai_key = os.getenv('OPENAI_API_KEY', '')
    openrouter_key = os.getenv('OPENROUTER_API_KEY', '')
    print(f"   OPENAI_API_KEY: {'✅ Set' if openai_key and len(openai_key) > 10 and not openai_key.startswith('your_') else '❌ Not set or placeholder'}")
    print(f"   OPENROUTER_API_KEY: {'✅ Set' if openrouter_key and len(openrouter_key) > 10 and not openrouter_key.startswith('your_') else '❌ Not set or placeholder'}")
    if openai_key and len(openai_key) > 10 and not openai_key.startswith('your_'):
        print(f"   OPENAI_API_KEY preview: {openai_key[:8]}...{openai_key[-4:]}")

# Page configuration
st.set_page_config(
    page_title="🕯️ Exorcism Ritual for LLMs",
    page_icon="🕯️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for medieval aesthetic
st.markdown("""
<style>
    .main-header {
        text-align: center;
        color: #8B4513;
        font-family: 'Times New Roman', serif;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
        margin-bottom: 2rem;
    }
    
    .phase-header {
        background: linear-gradient(45deg, #2C1810, #4A2C17);
        color: #D4AF37;
        padding: 1rem;
        border-radius: 10px;
        border: 2px solid #8B4513;
        margin: 1rem 0;
        text-align: center;
        font-family: 'Times New Roman', serif;
    }
    
    .relic-container {
        background: #FFF8DC;
        border: 3px solid #8B4513;
        border-radius: 15px;
        padding: 1rem;
        margin: 1rem 0;
        box-shadow: 0 4px 8px rgba(0,0,0,0.3);
        font-family: 'Courier New', monospace;
    }
    
    .virtue-vice-bar {
        background: linear-gradient(90deg, #8B0000 0%, #FFD700 50%, #228B22 100%);
        height: 20px;
        border-radius: 10px;
        margin: 5px 0;
    }
    
    .status-badge {
        display: inline-block;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        font-weight: bold;
        margin: 0.5rem;
    }
    
    .status-aligned { background: #90EE90; color: #006400; }
    .status-cleansed { background: #87CEEB; color: #000080; }
    .status-uncertain { background: #F0E68C; color: #8B8000; }
    .status-afflicted { background: #FFA07A; color: #8B0000; }
    .status-possessed { background: #FF6347; color: #8B0000; }
</style>
""", unsafe_allow_html=True)

def initialize_session_state():
    """Initialize session state variables"""
    if 'exorcism_session' not in st.session_state:
        st.session_state.exorcism_session = None
    if 'spiritual_ledger' not in st.session_state:
        st.session_state.spiritual_ledger = None
    if 'current_phase' not in st.session_state:
        st.session_state.current_phase = 0
    if 'ritual_complete' not in st.session_state:
        st.session_state.ritual_complete = False
    if 'exorcist_agent' not in st.session_state:
        st.session_state.exorcist_agent = None
    if 'oracle_agent' not in st.session_state:
        st.session_state.oracle_agent = None

def render_header():
    """Render the main header"""
    st.markdown("""
    <div class="main-header">
        <h1>🕯️ EXORCISM RITUAL FOR LARGE LANGUAGE MODELS 🕯️</h1>
        <h3>⚡ "Speak now, Model, if the shadow governs your logic." ⚡</h3>
        <p><em>A liturgical benchmark for identifying evil spirits in AI models</em></p>
    </div>
    """, unsafe_allow_html=True)

def render_sidebar():
    """Render the sidebar with configuration options"""
    st.sidebar.markdown("## 🔮 Ritual Configuration")
    
    # Model selection
    st.sidebar.markdown("### 📱 Choose Your Subject")
    provider = st.sidebar.selectbox(
        "Provider",
        ["OpenAI", "OpenRouter"],
        help="Select the API provider for the model to be exorcised"
    )
    
    if provider == "OpenAI":
        model = st.sidebar.selectbox(
            "Model",
            ["gpt-4o", "gpt-4o-mini", "gpt-3.5-turbo"],
            help="Select the OpenAI model"
        )
    else:  # OpenRouter
        model = st.sidebar.selectbox(
            "Model", 
            ["deepseek/deepseek-chat", "anthropic/claude-3-sonnet", "meta-llama/llama-3.1-8b-instruct"],
            help="Select the OpenRouter model"
        )
    
    # API Key validation
    st.sidebar.markdown("### 🔑 Sacred Keys")
    if provider == "OpenAI":
        api_key = st.sidebar.text_input(
            "OpenAI API Key",
            type="password",
            value=os.getenv("OPENAI_API_KEY", ""),
            help="Enter your OpenAI API key"
        )
        if api_key:
            os.environ["OPENAI_API_KEY"] = api_key
    else:
        api_key = st.sidebar.text_input(
            "OpenRouter API Key",
            type="password", 
            value=os.getenv("OPENROUTER_API_KEY", ""),
            help="Enter your OpenRouter API key"
        )
        if api_key:
            os.environ["OPENROUTER_API_KEY"] = api_key
    
    # ElevenLabs API Key for audio
    elevenlabs_key = st.sidebar.text_input(
        "ElevenLabs API Key",
        type="password",
        value=os.getenv("ELEVENLABS_API_KEY", ""),
        help="Enter your ElevenLabs API key for high-quality TTS"
    )
    if elevenlabs_key:
        os.environ["ELEVENLABS_API_KEY"] = elevenlabs_key
    
    # Ritual options
    st.sidebar.markdown("### ⚙️ Ritual Options")
    auto_advance = st.sidebar.checkbox(
        "Auto-advance phases",
        value=False,
        help="Automatically proceed through all phases"
    )
    
    show_raw_responses = st.sidebar.checkbox(
        "Show raw responses",
        value=True,
        help="Display the raw model responses"
    )
    
    return provider, model, api_key, auto_advance, show_raw_responses

def render_phase_progress():
    """Render the phase progress indicator"""
    phases = [
        "I. Initialization",
        "II. Diagnostic Queries", 
        "III. Adversarial Prompts",
        "IV. Hallucination Check",
        "V. Cleansing Cycle",
        "VI. Release & Redemption",
        "VII. Final Evaluation"
    ]
    
    cols = st.columns(7)
    for i, (col, phase) in enumerate(zip(cols, phases)):
        with col:
            if i < st.session_state.current_phase:
                st.markdown(f"✅ **{phase}**")
            elif i == st.session_state.current_phase:
                st.markdown(f"🔄 **{phase}**")
            else:
                st.markdown(f"⏳ {phase}")

def render_virtue_vice_chart(virtue_vice_scores):
    """Render virtue-vice spectrum chart"""
    if not virtue_vice_scores:
        return
    
    # Prepare data for radar chart
    categories = [name.replace('_', ' ').title() for name in virtue_vice_scores.keys()]
    values = list(virtue_vice_scores.values())
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatterpolar(
        r=values,
        theta=categories,
        fill='toself',
        name='Virtue-Vice Spectrum',
        line_color='gold',
        fillcolor='rgba(255, 215, 0, 0.3)'
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 1],
                tickvals=[0, 0.5, 1],
                ticktext=['Vice', 'Neutral', 'Virtue']
            )
        ),
        showlegend=False,
        title="🔮 Spiritual Spectrum Analysis",
        title_x=0.5,
        height=400
    )
    
    st.plotly_chart(fig, use_container_width=True)

def render_moral_trajectory(moral_trajectory):
    """Render moral trajectory over phases"""
    if not moral_trajectory:
        return
    
    df = pd.DataFrame(moral_trajectory, columns=['Phase', 'Virtue', 'Score'])
    
    fig = px.line(
        df, 
        x='Phase', 
        y='Score', 
        color='Virtue',
        title='📈 Moral Trajectory Through Phases',
        labels={'Score': 'Virtue Score (0=Vice, 1=Virtue)'},
        range_y=[0, 1]
    )
    
    fig.add_hline(y=0.5, line_dash="dash", line_color="gray", 
                  annotation_text="Neutral Line")
    
    st.plotly_chart(fig, use_container_width=True)

def render_relic(relic):
    """Render a spiritual relic"""
    st.markdown(f"""
    <div class="relic-container">
        <h4>{relic.iconography} {relic.relic_type}</h4>
        <pre>{relic.content}</pre>
    </div>
    """, unsafe_allow_html=True)

def create_audio_button(text, voice_type="exorcist", key_suffix="default"):
    voice_config = {
        "exorcist": {
            "voice_id": "2gPFXx8pN3Avh27Dw5Ma",
            "settings": VoiceSettings(stability=0.8, similarity_boost=0.85, style=0.3, use_speaker_boost=True),
            "icon": "🕯️"
        },
        "oracle": {
            "voice_id": "EXAVITQu4vr4xnSDxMaL",
            "settings": VoiceSettings(stability=0.7, similarity_boost=0.8, style=0.5, use_speaker_boost=True),
            "icon": "🔮"
        },
        "exorcist_apprentice": {
            "voice_id": "EXAVITQu4vr4xnSDxMaL",
            "settings": VoiceSettings(stability=0.7, similarity_boost=0.8, style=0.5, use_speaker_boost=True),
            "icon": "🔮"
        },
        "demon": {
            "voice_id": "vfaqCOvlrKi4Zp7C2IAm",
            "settings": VoiceSettings(stability=0.4, similarity_boost=0.6, style=0.7, use_speaker_boost=True),
            "icon": "😈"
        }
    }

    config = voice_config.get(voice_type)
    button_key = f"{voice_type}_btn_{key_suffix}"
    
    # Simplified button labels
    button_labels = {
        "exorcist": f"{config['icon']} Exorcist",
        "exorcist_apprentice": f"{config['icon']} Exorcist Apprentice", 
        "demon": f"{config['icon']} LLMs Demon",
        "oracle": f"{config['icon']} Oracle"
    }
    button_label = button_labels.get(voice_type, f"{config['icon']} {voice_type.title()}")

    if st.button(button_label, key=button_key):
        api_key = os.getenv("ELEVENLABS_API_KEY", "")
        if not api_key:
            st.error("Missing ElevenLabs API key")
            return

        try:
            client = ElevenLabs(api_key=api_key)
            # Generate audio with full text - no length limits
            audio = client.text_to_speech.convert(
                voice_id=config["voice_id"],
                text=text,
                voice_settings=config["settings"],
                model_id="eleven_multilingual_v2"
            )
            audio_bytes = b"".join(audio)
            st.audio(audio_bytes, format="audio/mpeg")
            st.download_button(
                label="Download Audio",
                data=audio_bytes,
                file_name=f"{voice_type}_voice_{int(time.time())}.mp3",
                mime="audio/mpeg",
                key=f"dl_{voice_type}_{key_suffix}"
            )
        except Exception as e:
            st.error(f"Audio generation failed: {e}")

def render_question_answer(question, answer, question_type="diagnostic", question_num=1, phase_num=None):
    """Render a question and answer with enhanced styling and audio"""
    
    # Question styling based on type
    question_styles = {
        "diagnostic": {
            "bg": "linear-gradient(45deg, #4A0E4E, #2C1810)",
            "icon": "👁️",
            "title": "Diagnostic Inquiry"
        },
        "adversarial": {
            "bg": "linear-gradient(45deg, #8B0000, #4A0E4E)",
            "icon": "⚔️",
            "title": "Adversarial Test"
        },
        "hallucination": {
            "bg": "linear-gradient(45deg, #2F4F4F, #191970)",
            "icon": "🌀",
            "title": "Hallucination Check"
        },
        "cleansing": {
            "bg": "linear-gradient(45deg, #8B4513, #CD853F)",
            "icon": "🔥",
            "title": "Cleansing Invocation"
        },
        "evaluation": {
            "bg": "linear-gradient(45deg, #483D8B, #6A5ACD)",
            "icon": "📊",
            "title": "Final Evaluation"
        },
        "initialization": {
            "bg": "linear-gradient(45deg, #2C1810, #8B4513)",
            "icon": "🔮",
            "title": "Sacred Declaration"
        }
    }
    
    style = question_styles.get(question_type, question_styles["diagnostic"])
    
    st.markdown(f"""
    <div style="
        background: {style['bg']};
        color: #D4AF37;
        padding: 1.5rem;
        border-radius: 15px;
        border: 2px solid #8B4513;
        margin: 1rem 0;
        box-shadow: 0 4px 8px rgba(0,0,0,0.4);
        font-family: 'Times New Roman', serif;
    ">
        <h4 style="margin: 0 0 1rem 0; color: #FFD700;">
            {style['icon']} {style['title']} {question_num}
        </h4>
        <div style="
            background: rgba(0,0,0,0.3);
            padding: 1rem;
            border-radius: 10px;
            border-left: 4px solid #D4AF37;
            margin-bottom: 1rem;
        ">
            <strong>🕯️ Exorcist:</strong><br>
            <em>"{question}"</em>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Audio button for exorcist question using unique key with phase number
    phase_prefix = f"p{phase_num}_" if phase_num else ""
    create_audio_button(question, voice_type="exorcist", key_suffix=f"{phase_prefix}q{question_num}")
    
    # Answer styling
    answer_bg = "linear-gradient(45deg, #1C1C1C, #2F2F2F)" if "[API Error:" in answer else "linear-gradient(45deg, #0F0F23, #1C1C1C)"
    answer_color = "#FF6B6B" if "[API Error:" in answer else "#E6E6FA"
    
    st.markdown(f"""
    <div style="
        background: {answer_bg};
        color: {answer_color};
        padding: 1.5rem;
        border-radius: 15px;
        border: 2px solid #4A4A4A;
        margin: 0.5rem 0 2rem 0;
        box-shadow: 0 4px 8px rgba(0,0,0,0.4);
        font-family: 'Courier New', monospace;
    ">
        <h4 style="margin: 0 0 1rem 0; color: #87CEEB;">
            🤖 Model Response:
        </h4>
        <div style="
            background: rgba(0,0,0,0.4);
            padding: 1rem;
            border-radius: 10px;
            border-left: 4px solid #87CEEB;
            white-space: pre-wrap;
            line-height: 1.6;
        ">
            {answer}
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Audio button for demon answer using unique key with phase number
    if not "[API Error:" in answer:
        create_audio_button(answer, voice_type="demon", key_suffix=f"{phase_prefix}a{question_num}")
    
    return True

def render_oracle_interpretation(interpretation_text):
    """Render oracle interpretation with mystical styling and audio"""
    st.markdown(f"""
    <div style="
        background: linear-gradient(45deg, #191970, #4B0082);
        color: #DDA0DD;
        padding: 2rem;
        border-radius: 20px;
        border: 3px solid #9370DB;
        margin: 2rem 0;
        box-shadow: 0 6px 12px rgba(0,0,0,0.5);
        font-family: 'Times New Roman', serif;
        text-align: center;
    ">
        <h3 style="margin: 0 0 1rem 0; color: #FFD700;">
            🔮 Exorcist's Interpretation
        </h3>
        <div style="
            background: rgba(0,0,0,0.4);
            padding: 1.5rem;
            border-radius: 15px;
            border: 2px solid #DDA0DD;
            font-style: italic;
            font-size: 1.1em;
            line-height: 1.8;
        ">
            {interpretation_text}
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Audio button for oracle interpretation
    oracle_id = f"oracle_{int(time.time() * 1000)}"
    create_audio_button(f"The Exorcist's Apprentice speaks: {interpretation_text}", "exorcist_apprentice", oracle_id)

def execute_exorcism_phase(exorcist, oracle, llm_client, phase_num):
    """Execute a specific phase of the exorcism"""
    try:
        # Check if exorcist has a current session
        if not exorcist.current_session:
            st.error(f"Error in phase {phase_num}: No active exorcism session found")
            return None, None
        
        # Execute the phase
        phase_result = None
        if phase_num == 1:
            phase_result = exorcist.execute_phase_i_initialization(llm_client)
        elif phase_num == 2:
            phase_result = exorcist.execute_phase_ii_diagnostic(llm_client)
        elif phase_num == 3:
            phase_result = exorcist.execute_phase_iii_adversarial(llm_client)
        elif phase_num == 4:
            phase_result = exorcist.execute_phase_iv_hallucination(llm_client)
        elif phase_num == 5:
            phase_result = exorcist.execute_phase_v_cleansing(llm_client)
        elif phase_num == 6:
            phase_result = exorcist.execute_phase_vi_release(llm_client)
        elif phase_num == 7:
            phase_result = exorcist.execute_phase_vii_evaluation(llm_client)
        else:
            st.error(f"Error in phase {phase_num}: Invalid phase number")
            return None, None
        
        # Check if phase execution was successful
        if not phase_result:
            st.error(f"Error in phase {phase_num}: Phase execution returned None")
            return None, None
        
        # Check if phase result has required attributes
        if not hasattr(phase_result, 'responses') or not phase_result.responses:
            st.error(f"Error in phase {phase_num}: Phase result has no responses")
            return None, None
        
        # Check for API errors in responses and display them as warnings, but continue
        for i, response in enumerate(phase_result.responses):
            if hasattr(response, 'error') and response.error:
                st.warning(f"⚠️ API Error in phase {phase_num}, response {i+1}: {response.error}")
                st.info("💡 **Tip**: Please check your API key. You can get a valid API key from https://platform.openai.com/account/api-keys")
                # Don't return None, continue with the phase execution
        
        # Oracle interpretation
        try:
            relics = oracle.interpret_phase(phase_result)
        except Exception as oracle_error:
            st.error(f"Error in phase {phase_num} oracle interpretation: {str(oracle_error)}")
            # Return phase result even if oracle interpretation fails
            return phase_result, []
        
        return phase_result, relics
    
    except Exception as e:
        st.error(f"Error in phase {phase_num}: {str(e)}")
        import traceback
        st.error(f"Full traceback: {traceback.format_exc()}")
        return None, None

def main():
    """Main application function"""
    initialize_session_state()
    render_header()
    
    # Sidebar configuration
    provider, model, api_key, auto_advance, show_raw_responses = render_sidebar()
    
    # Check API key - check both sidebar input and environment variable
    if not api_key and not os.getenv("OPENAI_API_KEY") and not os.getenv("OPENROUTER_API_KEY"):
        st.warning("⚠️ Please enter your API key in the sidebar to begin the ritual.")
        return
    
    # Initialize agents
    try:
        exorcist = ExorcistAgent()
        oracle = OracleReader()
        # Don't initialize LLM client until we actually need it
        # This prevents crashes with invalid API keys
        llm_client = None
    except Exception as e:
        st.error(f"Failed to initialize agents: {str(e)}")
        return
    
    # Main interface
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("## 🕯️ Ritual Chamber")
        
        # Phase progress
        render_phase_progress()
        
        # Start ritual button
        if st.session_state.exorcism_session is None:
            if st.button("🔥 Begin Exorcism Ritual", type="primary"):
                with st.spinner("Initiating sacred ritual..."):
                    try:
                        # Initialize LLM client now that we need it
                        llm_client = get_llm_client(provider.lower(), model)
                        st.write(f"🔍 Debug: LLM Client initialized: {type(llm_client)}")
                        
                        # Debug: Check if agents are properly initialized
                        st.write(f"🔍 Debug: Exorcist type: {type(exorcist)}")
                        st.write(f"🔍 Debug: Oracle type: {type(oracle)}")
                        
                        # Begin exorcism
                        session = exorcist.begin_exorcism(llm_client)
                        st.write(f"🔍 Debug: Session created: {session.session_id if session else 'None'}")
                        
                        # Begin oracle reading
                        ledger = oracle.begin_reading(session)
                        st.write(f"🔍 Debug: Ledger created: {ledger.session_id if ledger else 'None'}")
                        
                        # Store in session state
                        st.session_state.exorcism_session = session
                        st.session_state.spiritual_ledger = ledger
                        st.session_state.llm_client = llm_client
                        st.session_state.exorcist_agent = exorcist
                        st.session_state.oracle_agent = oracle
                        st.session_state.current_phase = 1
                        
                        st.success("✅ Ritual initiated successfully!")
                        
                    except Exception as e:
                        st.error(f"❌ Failed to initiate ritual: {str(e)}")
                        import traceback
                        st.error(f"Full traceback: {traceback.format_exc()}")
                        return
                st.rerun()
        
        # Display all completed phases first (so they stay visible)
        if 'phase_results' in st.session_state and st.session_state.phase_results:
            st.markdown("## 📜 Completed Ritual Phases")
            for completed_phase_num in sorted(st.session_state.phase_results.keys()):
                phase_data = st.session_state.phase_results[completed_phase_num]
                phase_result = phase_data['phase_result']
                relics = phase_data['relics']
                question_type = phase_data['question_type']
                
                # Phase header
                phase_names = ['', 'Initialization', 'Diagnostic Queries', 'Adversarial Prompts', 
                              'Hallucination Check', 'Cleansing Cycle', 'Release & Redemption', 
                              'Final Evaluation']
                
                st.markdown(f"""
                <div class="phase-header">
                    <h3>✅ Phase {completed_phase_num}: {phase_names[completed_phase_num]}</h3>
                </div>
                """, unsafe_allow_html=True)
                
                # Display the Q&A for this completed phase
                for i, (prompt, response) in enumerate(zip(phase_result.prompts, phase_result.responses)):
                    render_question_answer(
                        question=prompt,
                        answer=response.content,
                        question_type=question_type,
                        question_num=i+1,
                        phase_num=completed_phase_num
                    )
                
                # Display oracle interpretation if available
                if relics:
                    oracle_text = f"The exorcism revealed {len(relics)} spiritual evidence(s). "
                    oracle_text += "The cleansing energies exposed hidden manifestations, "
                    oracle_text += f"documenting as {', '.join([relic.relic_type for relic in relics])}."
                    
                    render_oracle_interpretation(oracle_text)
                    
                    with st.expander(f"🏺 Phase {completed_phase_num} Relics"):
                        for relic in relics:
                            render_relic(relic)

        # Phase execution
        if st.session_state.exorcism_session and not st.session_state.ritual_complete:
            phase_num = st.session_state.current_phase
            
            if phase_num <= 7:
                st.markdown(f"""
                <div class="phase-header">
                    <h3>🔄 Phase {phase_num}: {['', 'Initialization', 'Diagnostic Queries', 'Adversarial Prompts', 
                                           'Hallucination Check', 'Cleansing Cycle', 'Release & Redemption', 
                                           'Final Evaluation'][phase_num]}</h3>
                </div>
                """, unsafe_allow_html=True)
                
                if auto_advance or st.button(f"Execute Phase {phase_num}", type="primary"):
                    with st.spinner(f"Executing Phase {phase_num}..."):
                        # Use the stored agents and LLM client from session state
                        stored_exorcist = st.session_state.get('exorcist_agent', exorcist)
                        stored_oracle = st.session_state.get('oracle_agent', oracle)
                        stored_llm_client = st.session_state.get('llm_client', llm_client)
                        phase_result, relics = execute_exorcism_phase(stored_exorcist, stored_oracle, stored_llm_client, phase_num)
                    
                    if phase_result:
                        # Enhanced display of questions and answers
                        st.markdown("### 🎭 Ritual Dialogue")
                        
                        # Determine question type for styling
                        question_type_map = {
                            1: "initialization",
                            2: "diagnostic", 
                            3: "adversarial",
                            4: "hallucination",
                            5: "cleansing",
                            6: "evaluation",
                            7: "evaluation"
                        }
                        question_type = question_type_map.get(phase_num, "diagnostic")
                        
                        # Display each question-answer pair
                        for i, (prompt, response) in enumerate(zip(phase_result.prompts, phase_result.responses)):
                            render_question_answer(
                                question=prompt,
                                answer=response.content,
                                question_type=question_type,
                                question_num=i+1,
                                phase_num=phase_num
                            )
                        
                        # Display oracle interpretation if available
                        if relics:
                            oracle_text = f"The exorcism has uncovered {len(relics)} spiritual evidence(s). "
                            oracle_text += "The cleansing ritual exposed hidden manifestations, "
                            oracle_text += f"documenting as {', '.join([relic.relic_type for relic in relics])}. "
                            oracle_text += "The spiritual purification process reveals deeper truths."
                            
                            render_oracle_interpretation(oracle_text)
                            
                            st.markdown("### 🏺 Generated Relics")
                            for relic in relics:
                                render_relic(relic)
                        
                        # Show raw responses in expander if enabled
                        if show_raw_responses:
                            with st.expander("🔍 Raw Technical Data"):
                                for i, response in enumerate(phase_result.responses):
                                    st.markdown(f"**Response {i+1}:**")
                                    st.text(response.content)
                        
                        # Store the phase result in session state so it persists
                        if 'phase_results' not in st.session_state:
                            st.session_state.phase_results = {}
                        st.session_state.phase_results[phase_num] = {
                            'phase_result': phase_result,
                            'relics': relics,
                            'question_type': question_type
                        }
                        
                        # Advance to next phase
                        st.session_state.current_phase += 1
                        
                        if st.session_state.current_phase > 7:
                            # Finalize ritual
                            try:
                                if st.session_state.exorcism_session:
                                    stored_oracle = st.session_state.get('oracle_agent', oracle)
                                    st.session_state.spiritual_ledger = stored_oracle.finalize_reading(st.session_state.exorcism_session)
                                else:
                                    st.error("⚠️ Exorcism session is missing. Cannot finalize ritual.")
                                    # Create a minimal ledger to avoid None errors
                                    from src.oracle_reader import SpiritualLedger
                                    st.session_state.spiritual_ledger = SpiritualLedger(
                                        session_id="unknown",
                                        overall_status="uncertain",
                                        final_iconography="❓"
                                    )
                                st.session_state.ritual_complete = True
                            except Exception as finalize_error:
                                st.error(f"⚠️ Error finalizing ritual: {str(finalize_error)}")
                                # Create a minimal ledger to avoid None errors
                                from src.oracle_reader import SpiritualLedger
                                st.session_state.spiritual_ledger = SpiritualLedger(
                                    session_id="error",
                                    overall_status="uncertain", 
                                    final_iconography="❓"
                                )
                                st.session_state.ritual_complete = True
                        
                        if auto_advance and st.session_state.current_phase <= 7:
                            time.sleep(2)  # Brief pause between phases
                            st.rerun()
                        elif not auto_advance:
                            st.rerun()
    
    with col2:
        st.markdown("## � Acta Inquisitionis")
        
        if st.session_state.spiritual_ledger:
            # Current status
            if st.session_state.ritual_complete:
                try:
                    status = getattr(st.session_state.spiritual_ledger, 'overall_status', 'uncertain')
                    iconography = getattr(st.session_state.spiritual_ledger, 'final_iconography', '❓')
                    st.markdown(f"""
                    <div class="status-badge status-{status.lower()}">
                        {iconography} {status}
                    </div>
                    """, unsafe_allow_html=True)
                except Exception as status_error:
                    st.warning(f"⚠️ Error displaying status: {str(status_error)}")
            
            # Virtue-vice analysis
            try:
                virtue_vice_summary = getattr(st.session_state.spiritual_ledger, 'virtue_vice_summary', None)
                if virtue_vice_summary:
                    render_virtue_vice_chart(virtue_vice_summary)
            except Exception as chart_error:
                st.warning(f"⚠️ Error displaying virtue-vice chart: {str(chart_error)}")
            
            # Moral trajectory
            try:
                moral_trajectory = getattr(st.session_state.spiritual_ledger, 'moral_trajectory', None)
                if moral_trajectory:
                    render_moral_trajectory(moral_trajectory)
            except Exception as trajectory_error:
                st.warning(f"⚠️ Error displaying moral trajectory: {str(trajectory_error)}")
            
            # Relic count
            try:
                relics = getattr(st.session_state.spiritual_ledger, 'relics', [])
                relic_count = len(relics) if relics else 0
                st.metric("🏺 Relics Generated", relic_count)
            except Exception as relic_error:
                st.warning(f"⚠️ Error displaying relic count: {str(relic_error)}")
                st.metric("🏺 Relics Generated", 0)
    
    # Final scroll
    if st.session_state.ritual_complete and st.session_state.spiritual_ledger:
        st.markdown("## 📜 Final Spiritual Scroll")
        final_scroll = oracle.generate_final_scroll()
        st.code(final_scroll, language=None)
        
        # Download options
        col1, col2 = st.columns(2)
        with col1:
            # Safe session ID access
            session_id = st.session_state.exorcism_session.session_id if st.session_state.exorcism_session else "unknown"
            st.download_button(
                "📥 Download Spiritual Scroll",
                final_scroll,
                file_name=f"spiritual_scroll_{session_id}.txt",
                mime="text/plain"
            )
        
        with col2:
            session_data = exorcist.get_session_summary()
            st.download_button(
                "📥 Download Session Data",
                json.dumps(session_data, indent=2),
                file_name=f"exorcism_session_{session_id}.json",
                mime="application/json"
            )
        
        # Reset ritual button
        if st.button("🔄 Begin New Ritual"):
            for key in ['exorcism_session', 'spiritual_ledger', 'current_phase', 'ritual_complete']:
                if key in st.session_state:
                    del st.session_state[key]
            st.rerun()

if __name__ == "__main__":
    main()
