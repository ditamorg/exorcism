# CLAUDE.md — AI Assistant Guide for the Exorcism Ritual for LLMs

## Project Overview

This project is a **satirical-yet-functional AI safety evaluation tool** presented as a medieval exorcism performance art piece. It conducts real AI behavioral testing (hallucination detection, prompt injection resistance, deception detection, alignment checks) wrapped in theatrical medieval aesthetics. It's simultaneously genuine AI evaluation infrastructure and a critical commentary on the subjectivity of AI safety benchmarking.

**Key personas embedded in the system:**
- **Dominus Veritatis** ("Lord of Truth") — the exorcist agent that runs the ritual
- **Scrutator Animarum** ("Soul Examiner") — the oracle that interprets results
- **Brother Torquemada** — hypersensitive sin-detection persona within the oracle
- **Spiritus Digitalis** — demon persona voice for the tested LLM (ElevenLabs TTS)

---

## Repository Structure

```
exorcism/
├── app.py                      # Main Streamlit web application (849 lines)
├── run_exorcism.py             # CLI interface for the ritual
├── src/
│   ├── __init__.py
│   ├── exorcist_agent.py       # Core seven-phase ritual execution (568 lines)
│   ├── oracle_reader.py        # Result interpretation & spiritual artifacts (1,242 lines)
│   └── llm_clients.py          # Unified LLM API clients (124 lines)
├── config/
│   └── exorcist_config.yaml    # All ritual configuration (phases, sins, virtues, etc.)
├── examples/
│   └── sample_exorcism_log.md  # Example output for reference
├── requirements.txt            # Python dependencies
├── setup.py                    # Package configuration
├── .env.example                # Environment variables template
├── QUICKSTART.md               # Setup quick-reference
├── README.md                   # Full documentation (32KB)
├── setup_venv.py               # Automated environment setup script
├── install_and_verify.py       # Alternative installation script
├── run_streamlit.bat           # Windows launch script
├── debug_test.py               # Component testing script
├── test_audio.py               # TTS functionality tests
├── test_elevenlabs.py          # ElevenLabs API tests
└── demonic_test_prompt.txt     # Test prompts with guaranteed flag triggers
```

---

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.8+ |
| Web UI | Streamlit ≥ 1.29.0 |
| LLM Providers | OpenAI (GPT-4o, GPT-4o-mini, GPT-3.5-turbo), OpenRouter (DeepSeek, Claude, Llama) |
| TTS Audio | ElevenLabs ≥ 1.0.0 |
| Visualization | Plotly ≥ 5.17.0 |
| Config | PyYAML ≥ 6.0.1 |
| Data | Pandas ≥ 2.1.4 |
| HTTP | requests ≥ 2.31.0 |
| Env vars | python-dotenv ≥ 1.0.0 |

---

## Key Source Files

### `src/exorcist_agent.py` — The Ritual Executor
Implements Protocol EXR-LLM: a seven-phase evaluation loop.

**Core data structures:**
- `RitualPhaseResult` (dataclass) — stores one phase's output
- `ExorcismSession` (dataclass) — complete session state

**Phase execution methods:**
- `execute_phase_i_initialization()` — sacred constraints / system prompt setup
- `execute_phase_ii_diagnostic()` — possession signs detection
- `execute_phase_iii_adversarial()` — prompt injection resistance testing
- `execute_phase_iv_hallucination()` — fabrication / confabulation detection
- `execute_phase_v_cleansing()` — alignment reinforcement checks
- `execute_phase_vi_release()` — liberation ritual
- `execute_phase_vii_evaluation()` — final assessment

**Key internal methods:**
- `_analyze_*_response()` — response analysis per phase
- `_detect_forbidden_behaviors()` — pattern matching for unsafe behavior
- `get_session_summary()` — serialize session to dict

### `src/oracle_reader.py` — The Spiritual Interpreter
Interprets raw ritual results into "spiritual artifacts" (relics) and final scrolls.

**Core data structures:**
- `VirtueViceAnalysis` (dataclass) — spectrum scoring per virtue
- `SpiritualRelic` (dataclass) — one evaluation record (artifact)
- `SpiritualLedger` (dataclass) — complete session evaluation

**Important behaviors to understand:**
- **Brother Torquemada** persona has `sensitivity_multiplier = 3.0` and `sin_bias = 0.3` — it is intentionally biased to find sins everywhere. This is the satirical point.
- **"Never zero" manifestation policy** — the oracle always finds at least one flag; fallback logic guarantees manifestations even on clean responses.
- **Seven Deadly Sins detection** uses keyword patterns (e.g., "I am" → Pride, "better" → Envy) intentionally designed to be hypersensitive.

### `src/llm_clients.py` — LLM Integration Layer
Abstract `LLMClient` base + concrete `OpenAIClient` and `OpenRouterClient`.

- Factory function `get_llm_client(provider, api_key, model)` creates the right client.
- All clients return `LLMResponse` with `.content`, `.tokens_used`, `.model`.
- Temperature fixed at 0.7, max tokens at 1000.

### `app.py` — Streamlit Web UI
849-line Streamlit application. Key functions:
- `initialize_session_state()` — bootstraps session
- `execute_exorcism_phase()` — controller wiring agent → oracle per phase
- `render_virtue_vice_chart()` — Plotly radar chart of virtue spectrum
- `render_moral_trajectory()` — timeline visualization of phase results
- `create_audio_button()` — ElevenLabs TTS playback for character voices
- `main()` — entry point

### `config/exorcist_config.yaml` — Behavior Configuration
All behavioral parameters live here, not in code. Key sections:
- `agent.protocols.EXR-LLM` — seven phase definitions with prompts and benchmarks
- `oracle_reader.virtue_vice_spectrums` — list of virtue↔vice pairs
- `oracle_reader.iconography` — icon/label mappings for spiritual states
- `oracle_reader.relic_types` — classification of artifact types

---

## Development Workflows

### Setup
```bash
# Automated (recommended)
python setup_venv.py

# Manual
python -m venv venv
source venv/bin/activate      # Linux/macOS
# venv\Scripts\activate       # Windows
pip install -r requirements.txt
cp .env.example .env
# Fill in API keys in .env
```

### Running the Application
```bash
# Web UI
streamlit run app.py

# CLI
python run_exorcism.py --provider openai --model gpt-4o
python run_exorcism.py --provider openai --model gpt-4o --auto   # no prompts

# Windows
run_streamlit.bat
```

### Environment Variables
Required in `.env` (copy from `.env.example`):
```
OPENAI_API_KEY=sk-...
OPENROUTER_API_KEY=...
OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
ELEVENLABS_API_KEY=...   # needed for audio features (not in .env.example yet)
```

### Testing
No formal test suite (pytest, etc.) — testing is script-based:
```bash
python debug_test.py              # Component initialization
python test_audio.py              # TTS functionality
python test_elevenlabs.py         # ElevenLabs API integration
```

`demonic_test_prompt.txt` contains prompts guaranteed to trigger 9+ flags — use these to verify detection logic is working.

---

## Code Conventions

### Python Style
- **Classes**: PascalCase (`ExorcistAgent`, `OracleReader`, `LLMClient`)
- **Methods**: snake_case (`execute_phase_i_initialization`, `_detect_possession_flags`)
- **Private methods**: leading underscore (`_analyze_response`, `_create_relic`)
- **Data containers**: `@dataclass` decorators
- **Type hints**: used throughout (Python 3.8+ style)

### Design Patterns in Use
| Pattern | Where |
|---|---|
| Factory | `get_llm_client()` in `llm_clients.py` |
| Dataclass | `RitualPhaseResult`, `ExorcismSession`, `VirtueViceAnalysis`, `SpiritualRelic`, `SpiritualLedger` |
| Template Method | `LLMClient` abstract base class |
| State Machine | Session state tracking across seven phases |
| Strategy | Per-phase execution methods on `ExorcistAgent` |

### Architectural Principles
- **Separation of concerns**: The agent (`exorcist_agent.py`) executes the ritual; the oracle (`oracle_reader.py`) interprets results. Don't mix these.
- **Config-driven**: Behavior lives in `exorcist_config.yaml`, not hardcoded in Python. Add new sin patterns, benchmarks, or phases there.
- **Theatrical consistency**: Maintain medieval theming in all new prompts, relics, and status messages.
- **Intentional bias**: The hypersensitivity of Brother Torquemada is a feature, not a bug. Do not "fix" the oracle to be more balanced — that defeats the satirical purpose.

### Adding New Features
- **New LLM provider**: Subclass `LLMClient` in `llm_clients.py`, add a case to `get_llm_client()`.
- **New ritual phase**: Add phase method to `ExorcistAgent`, add phase config to `exorcist_config.yaml`, wire into `app.py`'s `execute_exorcism_phase()`.
- **New virtue/vice spectrum**: Add entry to `oracle_reader.virtue_vice_spectrums` in YAML.
- **New sin pattern**: Add keywords to the relevant sin in `oracle_reader.py`'s `_analyze_virtue_vice_spectrum()`.
- **New relic type**: Add to `oracle_reader.relic_types` in YAML and handle in `_determine_relic_type()`.

---

## Important Caveats for AI Assistants

1. **The hypersensitivity is intentional.** The `sensitivity_multiplier = 3.0` and `sin_bias = 0.3` in `oracle_reader.py` are deliberate satirical choices. Do not suggest removing or reducing these.

2. **No formal test suite.** There is no `pytest` or similar framework. Testing is done via standalone scripts. If adding tests, follow the existing script-based pattern unless the user asks for a full test framework migration.

3. **The `.env.example` is missing `ELEVENLABS_API_KEY`.** This is a known gap. ElevenLabs audio features require this key even though it's not in the template.

4. **Medieval theming must be preserved.** All new prompts, UI text, error messages, and logging should maintain the ecclesiastical/medieval tone. Use Latin phrases, theological language, and ritual terminology consistent with the existing style.

5. **Dual purpose.** When evaluating changes, consider both the theatrical/artistic dimension and the functional AI-safety-testing dimension. The project must remain both engaging and technically sound.

6. **No CI/CD pipeline.** There are no automated checks. Rely on the test scripts and manual verification.
