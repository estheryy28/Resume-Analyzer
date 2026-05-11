@echo off
echo ==========================================
echo   Pushing Resume Analyzer to GitHub...
echo ==========================================
echo.
echo Initializing Git...
git init
git add .
git commit -m "Initial commit: Resume Analyzer Fullstack App"
git branch -M main

echo.
echo Adding Remote: https://github.com/estheryy28/Resume-Analyzer.git
git remote add origin https://github.com/estheryy28/Resume-Analyzer.git

echo.
echo Pushing to GitHub...
git push -u origin main

echo.
echo Done! Press any key to exit.
pause
