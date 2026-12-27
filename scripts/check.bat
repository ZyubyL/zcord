@echo off
setlocal

set "failed=0"
call :run "ruff check" || set "failed=1"
call :run "ty check" || set "failed=1"
call :run "pyrefly check" || set "failed=1"
call :run "mypy" || set "failed=1"
call :run "basedpyright" || set "failed=1"

exit /b %failed%

:run
echo.
echo ========== %~1 ==========
uv run %~1 src/zcord
exit /b %ERRORLEVEL%
