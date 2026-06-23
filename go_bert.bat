@echo off
cd /d %~dp0
call conda activate only-bert && python omni_bert_api.py
pause
