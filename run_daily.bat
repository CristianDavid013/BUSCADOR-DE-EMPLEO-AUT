@echo off
cd /d "c:\Users\krist\Desktop\Nueva carpeta\antigravity\project linkedin"
echo --- %DATE% %TIME% --- >> logs\scheduler.log
echo Starting Career Center Automation...
python scripts/coordinador_central.py >> logs\scheduler.log 2>&1
echo Execution finished. Check logs/execution_*.log for details.
timeout /t 5
