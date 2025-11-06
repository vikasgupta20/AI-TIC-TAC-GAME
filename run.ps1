# Tic-Tac-Toe AI Launcher Script
# This script provides an easy menu to launch different game modes

Write-Host ""
Write-Host "================================" -ForegroundColor Cyan
Write-Host "   TIC-TAC-TOE AI GAME" -ForegroundColor Yellow
Write-Host "================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Select an option:" -ForegroundColor Green
Write-Host ""
Write-Host "  1. Play with GUI (Recommended)" -ForegroundColor White
Write-Host "  2. Play in Terminal/CLI" -ForegroundColor White
Write-Host "  3. Watch AI Demo" -ForegroundColor White
Write-Host "  4. Run Tests" -ForegroundColor White
Write-Host "  5. Install Dependencies" -ForegroundColor White
Write-Host "  6. Exit" -ForegroundColor White
Write-Host ""

$choice = Read-Host "Enter your choice (1-6)"

switch ($choice) {
    "1" {
        Write-Host ""
        Write-Host "Launching GUI..." -ForegroundColor Green
        python -m ui.gui
    }
    "2" {
        Write-Host ""
        Write-Host "Launching CLI..." -ForegroundColor Green
        python -m ui.cli
    }
    "3" {
        Write-Host ""
        Write-Host "Starting demo..." -ForegroundColor Green
        python demo.py
    }
    "4" {
        Write-Host ""
        Write-Host "Running tests..." -ForegroundColor Green
        pytest -v
    }
    "5" {
        Write-Host ""
        Write-Host "Installing dependencies..." -ForegroundColor Green
        pip install -r requirements.txt
        Write-Host ""
        Write-Host "Installation complete!" -ForegroundColor Green
        Write-Host "Press any key to continue..."
        $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
    }
    "6" {
        Write-Host ""
        Write-Host "Goodbye!" -ForegroundColor Cyan
        exit
    }
    default {
        Write-Host ""
        Write-Host "Invalid choice. Please run the script again." -ForegroundColor Red
    }
}

Write-Host ""
Write-Host "Press any key to exit..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
