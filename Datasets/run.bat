
@echo off

title CSV to MySQL Importer

echo ========================================
echo       CSV TO MYSQL DATABASE IMPORTER
echo ========================================

echo.
echo Checking Python installation...

python --version >nul 2>&1

IF ERRORLEVEL 1 (
    echo ERROR: Python is not installed or not in PATH.
    pause
    exit /b 1
)

echo Python is available.

echo.
echo Checking pip...

python -m pip --version >nul 2>&1

IF ERRORLEVEL 1 (
    echo ERROR: pip is not available.
    pause
    exit /b 1
)

echo.
echo Installing required modules...

python -m pip install --upgrade pip

python -m pip install pandas sqlalchemy pymysql

IF ERRORLEVEL 1 (
    echo ERROR: Module installation failed.
    pause
    exit /b 1
)

echo.
echo ========================================
echo       STARTING CSV IMPORT PROCESS
echo ========================================

python "%~dp0upload_to_mysql.py"

IF ERRORLEVEL 1 (
    echo.
    echo ERROR: CSV import process failed.
) ELSE (
    echo.
    echo CSV IMPORT COMPLETED SUCCESSFULLY!
)

echo.
pause
