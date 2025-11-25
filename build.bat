@echo off
SETLOCAL enabledelayedexpansion

SET mode=%1
:: Make sure mode isn't empty by asking the user
:while_mode
IF [%mode%]==[] (echo Enter mode. Use ALL to build everything. & SET /P mode= & GOTO :while_mode)

SET game=%2
:: Make sure game isn't empty by asking the user for what game to build
:while_game
IF [%game%]==[] (echo Enter game to build. Use ALL to build every game. & SET /P game= & GOTO :while_game)

rem Reroute into build.py and pass all arguments
python build.py %mode% %game%