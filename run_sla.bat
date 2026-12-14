@echo off
cd /d C:\Users\saila\Desktop\ticket\AI_Ticket_System\backend

"C:\Users\saila\Desktop\ticket\AI_Ticket_System\venv\Scripts\python.exe" manage.py check_sla >> C:\Users\saila\Desktop\ticket\AI_Ticket_System\sla_log.txt 2>&1