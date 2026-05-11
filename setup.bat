@echo off
echo ====================================================
echo  Resume Analyzer - Full Setup Script
echo ====================================================

echo.
echo [1/4] Installing Python Backend Dependencies...
cd /d "%~dp0Backend"
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: pip install failed. Make sure Python is installed.
    pause
    exit /b 1
)

echo.
echo [2/4] Downloading spaCy English Language Model...
python -m spacy download en_core_web_sm
if %errorlevel% neq 0 (
    echo WARNING: spaCy model download failed. Resume parsing will use fallback mode.
)

echo.
echo [3/4] Downloading NLTK Data (stopwords + punkt)...
python -c "import nltk; nltk.download('stopwords'); nltk.download('punkt'); nltk.download('averaged_perceptron_tagger'); nltk.download('maxent_ne_chunker'); nltk.download('words')"

echo.
echo [4/4] Installing Frontend Node.js Dependencies...
cd /d "%~dp0Frontend"
npm install
if %errorlevel% neq 0 (
    echo ERROR: npm install failed. Make sure Node.js is installed.
    pause
    exit /b 1
)

echo.
echo ====================================================
echo  Setup Complete!
echo.
echo  To start the application:
echo.
echo  Terminal 1 (Backend):
echo    cd Backend
echo    python app.py
echo.
echo  Terminal 2 (Frontend):
echo    cd Frontend
echo    npm run dev
echo.
echo  Then open: http://localhost:3000
echo  Login page: http://localhost:3000/login
echo ====================================================
pause
