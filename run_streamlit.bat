@echo off
echo 🕯️ Starting Exorcism Ritual for LLMs...
echo.
echo Activating virtual environment...
call venv\Scripts\activate.bat
echo.
echo Launching Streamlit application...
echo Open your browser to: http://localhost:8501
echo.
streamlit run app.py
pause