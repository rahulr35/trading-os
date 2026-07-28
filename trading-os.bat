@echo off
REM Trading OS CLI Wrapper
REM Run this from anywhere to execute Trading OS commands

cd /d "C:\Users\E7470\Documents\Workspace\trading-os"
.venv\Scripts\python -c "from trading_os.cli.main import run; run()" %*
