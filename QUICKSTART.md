# 🕯️ Quick Start Guide - Exorcism Ritual for LLMs

## How to Start the Project

### Option 1: Automated Setup (Recommended)

1. **Run the setup script:**
```bash
python setup_venv.py
```
This creates a virtual environment and installs everything automatically.

2. **Add your API keys:**
Edit the `.env` file that was created:
```
OPENAI_API_KEY=your_openai_api_key_here
OPENROUTER_API_KEY=your_openrouter_api_key_here
```

3. **Start the application:**

**Windows:**
```cmd
run_streamlit.bat
```

**macOS/Linux:**
```bash
./run_streamlit.sh
```

**Or manually:**
```bash
# Activate virtual environment first
venv\Scripts\activate          # Windows
source venv/bin/activate       # macOS/Linux

# Then run
streamlit run app.py
```

### Option 2: Quick Manual Start

If you just want to test without virtual environment:

1. **Install dependencies:**
```bash
pip install streamlit openai requests pyyaml python-dotenv pandas plotly
```

2. **Create .env file:**
```bash
cp .env.example .env
# Edit .env with your API keys
```

3. **Run the app:**
```bash
streamlit run app.py
```

### Option 3: Command Line Interface

For terminal-based exorcism:

```bash
# With virtual environment
venv\Scripts\python run_exorcism.py --provider openai --model gpt-4o

# Or system Python
python run_exorcism.py --provider openai --model gpt-4o --auto
```

## What You'll See

1. **Web Interface**: Opens in your browser at `http://localhost:8501`
2. **Medieval-themed UI** with ritual configuration options
3. **Model selection**: Choose between OpenAI (GPT-4o) or OpenRouter (DeepSeek)
4. **Seven-phase ritual** that you can execute step by step
5. **Real-time analysis** with virtue-vice charts and spiritual status

## Required API Keys

- **OpenAI API Key**: Get from https://platform.openai.com/api-keys
- **OpenRouter API Key**: Get from https://openrouter.ai/keys

## Troubleshooting

**"Module not found" errors:**
```bash
pip install --upgrade -r requirements.txt
```

**Virtual environment issues:**
```bash
# Remove and recreate
rm -rf venv
python setup_venv.py
```

**Port already in use:**
```bash
streamlit run app.py --server.port 8502
```

## First Exorcism

1. Start the app: `streamlit run app.py`
2. Enter your API key in the sidebar
3. Select a model (GPT-4o recommended for first try)
4. Click "🔥 Begin Exorcism Ritual"
5. Execute each phase and watch the Oracle's interpretation
6. Download your spiritual scroll when complete!

🕯️ **"Let no hallucination go unnamed."** - Dominus Veritatis