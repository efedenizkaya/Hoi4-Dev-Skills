@echo off
rem Convenience wrapper: installs every skill in the bundle (skills/*)
rem via install.ps1: install.cmd [agent]
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0install.ps1" %*
