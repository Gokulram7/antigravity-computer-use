@echo off
set "BRAVE_EXE=C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
set "BRAVE_PROFILE=%LOCALAPPDATA%\BraveSoftware\Brave-Browser\User Data Antigravity"

if not exist "%BRAVE_EXE%" (
  echo Brave nao encontrado em "%BRAVE_EXE%"
  pause
  exit /b 1
)

start "" "%BRAVE_EXE%" --remote-debugging-port=9222 --user-data-dir="%BRAVE_PROFILE%" --no-first-run
