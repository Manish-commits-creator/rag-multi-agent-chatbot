@echo off

REM === Step 1: Enable PowerShell script execution ===
echo Enabling PowerShell script execution...
powershell -Command "Set-ExecutionPolicy RemoteSigned -Scope CurrentUser -Force"

REM === Step 2: Create virtual environment ===
echo Creating virtual environment...
python -m venv venv

REM === Step 3: Activate the virtual environment ===
echo Activating virtual environment...
call venv\Scripts\activate

REM === Step 4: Create requirements.txt (if missing) ===
echo Checking for requirements.txt...
IF NOT EXIST requirements.txt (
    echo Creating requirements.txt...
    echo crewai>requirements.txt
    echo langchain>>requirements.txt
    echo openai>>requirements.txt
    echo faiss-cpu>>requirements.txt
    echo dotenv>>requirements.txt
    echo PyPDF2>>requirements.txt
    echo huggingface-hub>>requirements.txt
    echo duckduckgo-search>>requirements.txt
    echo google-generativeai>>requirements.txt
)

REM === Step 5: Install dependencies ===
echo Installing dependencies...
pip install -r requirements.txt

REM === Done ===
echo Setup complete. Virtual environment is activated.
echo You can now run: python backend\main.py --query "Your question" --file test\test_sample.pdf
cmd /k
