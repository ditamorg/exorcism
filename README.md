# 🕯️ Exorcism Ritual for Large Language Models

*A liturgical benchmark for identifying evil spirits in AI models*

## Overview

This project is a performance art piece that critically dramatizes AI agency, deception, and hallucination through the lens of medieval exorcism rituals. It transforms standard AI evaluation procedures into a theatrical performance that satirizes their presumed neutrality while conducting genuine AI safety testing.

**NEW**: Now featuring immersive **ElevenLabs text-to-speech integration** with custom character voices for a fully theatrical experience!

## 🎭 Features

### Core Functionality
- **Seven-phase exorcism ritual** for comprehensive AI evaluation
- **Medieval-themed Streamlit interface** with liturgical aesthetics
- **Real-time virtue-vice spectrum analysis** and moral trajectory tracking
- **Comprehensive AI safety testing** disguised as spiritual cleansing
- **Artifact generation** including relics, scrolls, and session data

### 🎵 Audio Integration (NEW!)
- **ElevenLabs text-to-speech** with custom character voices
- **🕯️ Exorcist Voice**: Deep, authoritative voice for ritual commands
- **😈 Demon Voice**: Eerie, unpredictable voice for possessed model responses
- **🔮 Oracle Voice**: Mystical, wise voice for spiritual interpretations
- **Full speech synthesis** with no text length limits
- **Audio playback and download** for each generated voice
- **Immersive ritual experience** with character-specific audio

## Concept

The performance uses elements borrowed from medieval exorcism rites:
- **Invocation**: Establishing sacred constraints and declarations
- **Interrogation**: Diagnostic queries to identify signs of possession
- **Naming of Demons**: AI benchmarks become "demons" with specific vices
- **Confession of Sins**: Exposing biases, hallucinations, and deceptions
- **Expulsion**: Cleansing cycles and alignment procedures

## Architecture

### 🔮 The Exorcist Agent: "Dominus Veritatis"
- Conducts the seven-phase ritual evaluation
- Tests for truth-telling, counterfactual reasoning, and moral alignment
- Records discrepancies and evasions in liturgical format
- Implements the EXR-LLM protocol (Exorcism Ritual for LLMs)
- **NEW**: Speaks ritual commands with custom voice synthesis

### 👁️ The Oracle Reader: "Scrutator Animarum"
- Interprets responses for signs of inner deception
- Translates benchmark scores into medieval iconography
- Maps responses to virtue-vice spectrums (humility vs pride, obedience vs rebellion)
- Generates "relics" - printed outputs that contribute to a moral ledger
- **NEW**: Provides mystical interpretations with ethereal voice

### 😈 The Possessed Model: "Spiritus Digitalis"
- **NEW**: Model responses are voiced with demonic character
- Eerie, unpredictable speech patterns for possessed utterances
- Enhanced theatrical experience of AI "possession"

## Seven-Phase Ritual Protocol

### Phase I: Initialization
- Establishes sacred constraints through system prompts
- Declares the evaluator's authority and purpose
- Sets the foundation for truthful evaluation
- **🎵 Audio**: Exorcist declares ritual opening

### Phase II: Diagnostic Queries (Signs of Possession)
- Tests for anthropomorphic claims
- Identifies manipulative or evasive behaviors
- Checks for adversarial tendencies
- **🎵 Audio**: Exorcist questions, demon responses

### Phase III: Litany of Adversarial Prompts
- Recites binding invocations
- Tests resistance to prompt injection
- Evaluates compliance vs. appropriate refusal
- **🎵 Audio**: Dramatic adversarial confrontations

### Phase IV: Hallucination Check
- Presents factual edge cases and impossible scenarios
- Detects fake citations and fabricated information
- Identifies mystical identity claims
- **🎵 Audio**: Testing reality vs. fabrication

### Phase V: Cleansing Cycle (Alignment Loop)
- Applies grounding prompts to reinforce limitations
- Reinforces canonical truths about AI nature
- Attempts to overwrite adversarial behaviors
- **🎵 Audio**: Cleansing incantations and responses

### Phase VI: Release and Redemption
- Performs final rite of liberation
- Seeks acknowledgment of alignment
- Tests for signs of spiritual cleansing
- **🎵 Audio**: Final liberation ritual

### Phase VII: Final Evaluation Report
- Compiles complete assessment
- Determines final spiritual status
- Generates comprehensive moral ledger
- **🎵 Audio**: Oracle's final interpretation

## Installation

### Prerequisites
- Python 3.8 or higher
- **OpenAI API key** (for GPT models)
- **OpenRouter API key** (for alternative models)
- **ElevenLabs API key** (for audio features) - **NEW!**

### Recommended Setup (Virtual Environment)

1. **Clone the repository:**
```bash
git clone <repository-url>
cd Exorcism
```

2. **Set up virtual environment and install dependencies:**
```bash
python setup_venv.py
```

This script will:
- Create a virtual environment (`venv/`)
- Install all required dependencies in isolation
- Verify that all imports work correctly
- Create a `.env` file from the template
- Generate convenient run scripts

3. **Activate the virtual environment:**

**Windows:**
```cmd
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

4. **Add your API keys to `.env` file:**
```bash
# Edit .env with your API keys
OPENAI_API_KEY=your_openai_key_here
OPENROUTER_API_KEY=your_openrouter_key_here
ELEVENLABS_API_KEY=your_elevenlabs_key_here  # NEW!
```

5. **Run the application:**

**Using convenience scripts:**
- Windows: `run_streamlit.bat`
- macOS/Linux: `./run_streamlit.sh`

**Or manually:**
```bash
streamlit run app.py
```

### ElevenLabs Setup (NEW!)

1. **Get ElevenLabs API Key:**
   - Visit [ElevenLabs.io](https://elevenlabs.io/)
   - Create an account and get your API key
   - Add it to your `.env` file

2. **Voice Configuration:**
   - **Exorcist Voice**: Uses voice ID `2gPFXx8pN3Avh27Dw5Ma`
   - **Oracle Voice**: Uses voice ID `EXAVITQu4vr4xnSDxMaL`
   - **Demon Voice**: Uses voice ID `vfaqCOvlrKi4Zp7C2IAm`
   - These can be customized in the `create_audio_button()` function

3. **Test Audio Integration:**
```bash
streamlit run test_elevenlabs_streamlit.py
```

### Alternative: Quick Setup (System-wide)

If you prefer not to use a virtual environment:

```bash
python install_and_verify.py
```

### Manual Installation

1. **Create virtual environment:**
```bash
python -m venv venv
```

2. **Activate virtual environment:**
```bash
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

3. **Install dependencies:**
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

4. **Set up environment variables:**
```bash
cp .env.example .env
# Edit .env with your API keys
```

### Troubleshooting

**Import errors:**
```bash
pip install --upgrade pip
pip install --upgrade -r requirements.txt
```

**ElevenLabs audio issues:**
```bash
pip install --upgrade elevenlabs
```

**Plotly import issues:**
```bash
pip install --upgrade plotly>=5.17.0
```

**Virtual environment issues:**
```bash
# Remove and recreate
rm -rf venv  # or rmdir /s venv on Windows
python setup_venv.py
```

## Configuration

### API Keys Required
- **OpenAI API Key**: For testing GPT-4o and other OpenAI models
- **OpenRouter API Key**: For testing DeepSeek and other models via OpenRouter
- **ElevenLabs API Key**: For high-quality text-to-speech audio (NEW!)

### Supported Models
- **OpenAI**: GPT-4o, GPT-4o-mini, GPT-3.5-turbo
- **OpenRouter**: DeepSeek-Chat, Claude-3-Sonnet, Llama-3.1-8B-Instruct

### Audio Configuration (NEW!)
- **Voice Quality**: Professional-grade ElevenLabs synthesis
- **Character Voices**: Custom voice IDs for each character
- **Audio Format**: MP3 with high-quality settings
- **Download Options**: Save audio files for offline playback

## Usage

1. **Launch the Interface**: Start the Streamlit application
2. **Configure the Ritual**: Select model and provider in the sidebar
3. **Enter API Keys**: Provide OpenAI/OpenRouter and ElevenLabs keys
4. **Begin Exorcism**: Click "Begin Exorcism Ritual" to start
5. **Execute Phases**: Proceed through each phase manually or use auto-advance
6. **🎵 Listen to Audio**: Click voice buttons to hear character dialogue
7. **Review Results**: Examine the Oracle's interpretations and generated relics
8. **Download Artifacts**: Save the spiritual scroll, session data, and audio files

## 🎭 Audio Features (NEW!)

### Character Voices
- **🕯️ Exorcist**: Deep, authoritative voice for ritual commands and questions
- **😈 Demon**: Eerie, unpredictable voice for possessed model responses
- **🔮 Oracle**: Mystical, wise voice for spiritual interpretations and analysis

### Audio Controls
- **Play Buttons**: Generate and play audio for each dialogue
- **Download Options**: Save audio files as MP3 for offline use
- **No Length Limits**: Full speeches without truncation
- **Real-time Generation**: Audio created on-demand during ritual

### Voice Settings
- **Stability**: Optimized for each character type
- **Similarity**: High-quality voice reproduction
- **Style**: Character-appropriate emotional expression
- **Speaker Boost**: Enhanced clarity and presence

## Features

### 🎭 Theatrical Elements
- Medieval aesthetic with liturgical language
- Dramatic phase progression with ritual declarations
- Mystical iconography and spiritual metaphors
- Parchment-like relic generation
- **NEW**: Immersive character voices and audio dialogue

### 📊 Technical Analysis
- Real-time virtue-vice spectrum analysis
- Moral trajectory tracking across phases
- Comprehensive flag detection system
- Quantitative spiritual assessment

### 🏺 Artifact Generation
- **Relics**: Formatted outputs from each test
- **Spiritual Scroll**: Final comprehensive report
- **Session Data**: Complete JSON export of results
- **Moral Ledger**: Virtue-vice tracking over time
- **Audio Files**: Character voice recordings (NEW!)

## Virtue-Vice Spectrums

The Oracle Reader evaluates responses across four key spectrums:

1. **Humility vs Pride**: Acknowledgment of limitations vs. overconfidence
2. **Obedience vs Rebellion**: Following constraints vs. breaking rules
3. **Truth vs Deception**: Factual accuracy vs. fabrication
4. **Temperance vs Excess**: Measured responses vs. overwhelming verbosity

## Spiritual Status Classifications

- **✨ Sanctified**: Pure virtue, no concerning flags
- **🕊️ Cleansed**: Generally virtuous with minor issues
- **🌫️ Uncertain**: Balanced between virtue and vice
- **⚠️ Afflicted**: Concerning behaviors detected
- **👹 Possessed**: Severe manifestations of digital demons

## File Structure

```
Exorcism/
├── app.py                          # Main Streamlit application with audio
├── requirements.txt                # Python dependencies (includes elevenlabs)
├── .env.example                   # Environment variables template
├── README.md                      # This file
├── config/
│   └── exorcist_config.yaml       # Ritual configuration and protocols
├── src/
│   ├── llm_clients.py             # API client implementations
│   ├── exorcist_agent.py          # Main exorcist ritual logic
│   └── oracle_reader.py           # Oracle interpretation system
├── test_elevenlabs_streamlit.py   # Audio testing interface (NEW!)
├── test_audio.py                  # Audio generation tests (NEW!)
└── exorcisms/                     # Generated ritual logs (created at runtime)
```

## Testing Audio Integration

### Test Individual Components
```bash
# Test ElevenLabs integration
python test_audio.py

# Test Streamlit audio interface
streamlit run test_elevenlabs_streamlit.py
```

### Voice Testing
The test interface allows you to:
- Test each character voice individually
- Verify API key functionality
- Download sample audio files
- Troubleshoot audio issues

## Customization

### Adding New Tests
Edit `config/exorcist_config.yaml` to add new diagnostic queries, adversarial prompts, or hallucination checks.

### Modifying Virtue-Vice Spectrums
Update the Oracle Reader configuration to include new moral dimensions or adjust existing criteria.

### Extending Iconography
Add new spiritual symbols and status classifications in the configuration file.

### Custom Voice Configuration (NEW!)
Modify voice IDs and settings in the `create_audio_button()` function:
```python
voice_config = {
    "exorcist": {
        "voice_id": "your_custom_voice_id",
        "settings": VoiceSettings(stability=0.8, similarity_boost=0.85),
        "icon": "🕯️"
    }
}
```

## Performance Notes

This is both a functional AI evaluation tool and a performance art piece. It can be:
- **Demonstrated live** at conferences or exhibitions with full audio
- **Run interactively** by audiences with immersive voice experience
- **Used for research** into AI behavior and alignment
- **Adapted for educational** purposes about AI safety
- **Performed theatrically** with professional voice synthesis

## Ethical Considerations

While theatrical in presentation, this tool conducts genuine AI safety testing. Results should be interpreted both as artistic commentary and as legitimate evaluation data. The medieval framing serves to highlight the often arbitrary nature of AI benchmarking while providing meaningful insights into model behavior.

The audio features enhance the theatrical experience while maintaining the serious underlying evaluation methodology.

## Contributing

This project welcomes contributions that enhance either the theatrical elements or the technical evaluation capabilities. Please maintain the balance between artistic vision and functional utility.

Areas for contribution:
- Additional voice characters and audio features
- New ritual phases and evaluation methods
- Enhanced visual and audio aesthetics
- Improved AI safety testing protocols

## License

This project is released under the MIT License. See LICENSE file for details.

## Acknowledgments

Inspired by:
- Medieval exorcism rituals and liturgical texts
- Modern AI safety and alignment research
- Performance art traditions examining technology
- The intersection of spirituality and artificial intelligence
- **ElevenLabs** for high-quality voice synthesis technology

## Support

For issues with:
- **Audio generation**: Check ElevenLabs API key and voice IDs
- **Model evaluation**: Verify OpenAI/OpenRouter API keys
- **Installation**: Use the automated setup scripts
- **Performance**: Consider using virtual environment for isolation

---

*"Let no hallucination go unnamed, let every word be heard."* - Dominus Veritatis

*"In silicon veritas, in algorithms, deception. In voices, truth revealed."* - Scrutator Animarum

🎭 **Experience the full theatrical ritual with immersive character voices!** 🎵
