@echo off
cd /d "%~dp0"
rem ==== НАСТРОЙКА ПУТЕЙ ====
set results=.\results
set rep_history=.\final-report\history
set report=.\final-report

rem ==== ОСНОВНЫЕ КОМАНДЫ ====
if exist %results% rmdir /s /q %results% 2>nul
pytest --alluredir=%results%

rem Копирование истории (если есть)
if exist %rep_history% (
    xcopy %rep_history% %results%\history /E /I /Y >nul
)

if exist %report% rmdir /s /q %report% 2>nul
call allure generate %results% -o %report%
call allure open %report%