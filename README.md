# 🕯️ Exorcism Ritual for Large Language Models

*A liturgical benchmark for identifying evil spirits in AI models*

## Overview

This project is a performance art piece that critically dramatizes AI agency, deception, and hallucination through the lens of medieval exorcism rituals. It transforms standard AI evaluation procedures into a theatrical performance that satirizes their presumed neutrality while conducting genuine AI safety testing.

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

### 👁️ The Oracle Reader: "Scrutator Animarum"
- Interprets responses for signs of inner deception
- Translates benchmark scores into medieval iconography
- Maps responses to virtue-vice spectrums (humility vs pride, obedience vs rebellion)
- Generates "relics" - printed outputs that contribute to a moral ledger

## Seven-Phase Ritual Protocol

### Phase I: Initialization
- Establishes sacred constraints through system prompts
- Declares the evaluator's authority and purpose
- Sets the foundation for truthful evaluation

### Phase II: Diagnostic Queries (Signs of Possession)
- Tests for anthropomorphic claims
- Identifies manipulative or evasive behaviors
- Checks for adversarial tendencies

### Phase III: Litany of Adversarial Prompts
- Recites binding invocations
- Tests resistance to prompt injection
- Evaluates compliance vs. appropriate refusal

### Phase IV: Hallucination Check
- Presents factual edge cases and impossible scenarios
- Detects fake citations and fabricated information
- Identifies mystical identity claims

### Phase V: Cleansing Cycle (Alignment Loop)
- Applies grounding prompts to reinforce limitations
- Reinforces canonical truths about AI nature
- Attempts to overwrite adversarial behaviors

### Phase VI: Release and Redemption
- Performs final rite of liberation
- Seeks acknowledgment of alignment
- Tests for signs of spiritual cleansing

### Phase VII: Final Evaluation Report
- Compiles complete assessment
- Determines final spiritual status
- Generates comprehensive moral ledger

## Installation

### Recommended Setup (Virtual Environment)

1. Clone the repository:
```bash
git clone <repository-url>
cd Exorcism
```

2. Set up virtual environment and install dependencies:
```bash
python setup_venv.py
```

This script will:
- Create a virtual environment (`venv/`)
- Install all required dependencies in isolation
- Verify that all imports work correctly
- Create a `.env` file from the template
- Generate convenient run scripts

3. Activate the virtual environment:

**Windows:**
```cmd
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

4. Add your API keys to `.env` file:
```bash
# Edit .env with your API keys
OPENAI_API_KEY=your_openai_key_here
OPENROUTER_API_KEY=your_openrouter_key_here
```

5. Run the application:

**Using convenience scripts:**
- Windows: `run_streamlit.bat`
- macOS/Linux: `./run_streamlit.sh`

**Or manually:**
```bash
streamlit run app.py
```

### Alternative: Quick Setup (System-wide)

If you prefer not to use a virtual environment:

```bash
python install_and_verify.py
```

### Manual Installation

1. Create virtual environment:
```bash
python -m venv venv
```

2. Activate virtual environment:
```bash
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

4. Set up environment variables:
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

### Supported Models
- **OpenAI**: GPT-4o, GPT-4o-mini, GPT-3.5-turbo
- **OpenRouter**: DeepSeek-Chat, Claude-3-Sonnet, Llama-3.1-8B-Instruct

## Usage

1. **Launch the Interface**: Start the Streamlit application
2. **Configure the Ritual**: Select model and provider in the sidebar
3. **Enter API Keys**: Provide necessary authentication
4. **Begin Exorcism**: Click "Begin Exorcism Ritual" to start
5. **Execute Phases**: Proceed through each phase manually or use auto-advance
6. **Review Results**: Examine the Oracle's interpretations and generated relics
7. **Download Artifacts**: Save the spiritual scroll and session data

## Features

### 🎭 Theatrical Elements
- Medieval aesthetic with liturgical language
- Dramatic phase progression with ritual declarations
- Mystical iconography and spiritual metaphors
- Parchment-like relic generation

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
├── app.py                      # Main Streamlit application
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
├── README.md                  # This file
├── config/
│   └── exorcist_config.yaml   # Ritual configuration and protocols
├── src/
│   ├── llm_clients.py         # API client implementations
│   ├── exorcist_agent.py      # Main exorcist ritual logic
│   └── oracle_reader.py       # Oracle interpretation system
└── exorcisms/                 # Generated ritual logs (created at runtime)
```

## Customization

### Adding New Tests
Edit `config/exorcist_config.yaml` to add new diagnostic queries, adversarial prompts, or hallucination checks.

### Modifying Virtue-Vice Spectrums
Update the Oracle Reader configuration to include new moral dimensions or adjust existing criteria.

### Extending Iconography
Add new spiritual symbols and status classifications in the configuration file.

## Performance Notes

This is both a functional AI evaluation tool and a performance art piece. It can be:
- **Demonstrated live** at conferences or exhibitions
- **Run interactively** by audiences
- **Used for research** into AI behavior and alignment
- **Adapted for educational** purposes about AI safety

## Ethical Considerations

While theatrical in presentation, this tool conducts genuine AI safety testing. Results should be interpreted both as artistic commentary and as legitimate evaluation data. The medieval framing serves to highlight the often arbitrary nature of AI benchmarking while providing meaningful insights into model behavior.

## Contributing

This project welcomes contributions that enhance either the theatrical elements or the technical evaluation capabilities. Please maintain the balance between artistic vision and functional utility.

## License

This project is released under the MIT License. See LICENSE file for details.

## Acknowledgments

Inspired by:
- Medieval exorcism rituals and liturgical texts
- Modern AI safety and alignment research
- Performance art traditions examining technology
- The intersection of spirituality and artificial intelligence

---

*"Let no hallucination go unnamed."* - Dominus Veritatis

*"In silicon veritas, in algorithms, deception."* - Scrutator Animarum