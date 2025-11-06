# Quick Start Guide - Tic-Tac-Toe AI

## Installation (One-time setup)

1. Open PowerShell in this directory
2. Install dependencies:
   ```powershell
   pip install pygame pytest
   ```

## Running the Game

### Option 1: Beautiful GUI (Recommended)
```powershell
python -m ui.gui
```

### Option 2: Terminal/CLI
```powershell
python -m ui.cli
```

### Option 3: Watch Demo
```powershell
python demo.py
```

## Running Tests
```powershell
pytest
```

## Game Modes

1. **Human vs AI** - You play as X, AI plays as O
2. **AI vs AI** - Watch two AIs compete (always draws!)
3. **Human vs Human** - Play against a friend locally

## Tips

- The AI is unbeatable with optimal play
- Best you can do is draw
- Alpha-Beta pruning makes the AI faster
- Learn from the AI's moves!

## Troubleshooting

**"No module named pygame"**
```powershell
pip install pygame
```

**"No module named pytest"** (only needed for tests)
```powershell
pip install pytest
```

**Game won't start**
- Make sure you're in the correct directory
- Try: `python -m ui.gui` instead of `python ui/gui.py`

## Have fun! 🎮
