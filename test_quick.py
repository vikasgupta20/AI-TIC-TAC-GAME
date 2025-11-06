"""
Quick test to verify the game works correctly.
"""

from game.board import Board
from ai.minimax import MinimaxAI

def test_basic_game():
    """Test a basic game scenario."""
    print("Testing basic game functionality...")
    
    # Create board
    board = Board()
    print("✓ Board created")
    
    # Test some moves
    assert board.make_move(0, 0) == True
    assert board.make_move(1, 1) == True
    print("✓ Moves working")
    
    # Test AI
    ai = MinimaxAI(Board.PLAYER_X, use_alpha_beta=True)
    move = ai.get_best_move(board)
    assert move is not None
    print(f"✓ AI working (suggested move: {move})")
    
    print("\n✅ All basic tests passed!")
    print("\nYou can now run:")
    print("  python -m ui.gui    (for GUI)")
    print("  python -m ui.cli    (for CLI)")
    print("  python demo.py      (for demo)")

if __name__ == "__main__":
    test_basic_game()
