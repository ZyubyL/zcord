@echo off
setlocal

call :run "ruff check"
call :run "ty check"
call :run "pyrefly check"
call :run "mypy"
call :run "basedpyright"

exit /b 0

:run
echo.
echo ========== %~1 ==========
uv run %~1 src/zcord
exit /b 0
