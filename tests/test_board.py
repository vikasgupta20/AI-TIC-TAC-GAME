"""
Unit tests for game board logic.

Tests cover:
- Board initialization and state management
- Move validation and application
- Win/draw detection
- Move history and undo functionality
"""

import pytest
from game.board import Board


class TestBoardInitialization:
    """Tests for board initialization."""
    
    def test_new_board_is_empty(self):
        """Test that a new board has all empty cells."""
        board = Board()
        assert len(board.get_legal_moves()) == 9
        
        for row in range(3):
            for col in range(3):
                assert board.get_cell(row, col) == Board.EMPTY
    
    def test_new_board_starts_with_x(self):
        """Test that X starts first."""
        board = Board()
        assert board.current_player == Board.PLAYER_X
    
    def test_board_size(self):
        """Test board dimensions."""
        board = Board()
        assert board.size == 3
        assert len(board.board) == 3
        assert len(board.board[0]) == 3


class TestMoveValidation:
    """Tests for move validation."""
    
    def test_valid_move_on_empty_cell(self):
        """Test that moves to empty cells are valid."""
        board = Board()
        assert board.is_valid_move(0, 0) is True
        assert board.is_valid_move(1, 1) is True
        assert board.is_valid_move(2, 2) is True
    
    def test_invalid_move_out_of_bounds(self):
        """Test that out-of-bounds moves are invalid."""
        board = Board()
        assert board.is_valid_move(-1, 0) is False
        assert board.is_valid_move(0, 3) is False
        assert board.is_valid_move(3, 3) is False
    
    def test_invalid_move_on_occupied_cell(self):
        """Test that moves to occupied cells are invalid."""
        board = Board()
        board.make_move(1, 1)
        assert board.is_valid_move(1, 1) is False
    
    def test_legal_moves_decreases_with_moves(self):
        """Test that legal moves list decreases as moves are made."""
        board = Board()
        assert len(board.get_legal_moves()) == 9
        
        board.make_move(0, 0)
        assert len(board.get_legal_moves()) == 8
        
        board.make_move(1, 1)
        assert len(board.get_legal_moves()) == 7


class TestMoveApplication:
    """Tests for making moves."""
    
    def test_make_valid_move(self):
        """Test making a valid move."""
        board = Board()
        result = board.make_move(0, 0)
        
        assert result is True
        assert board.get_cell(0, 0) == Board.PLAYER_X
        assert board.current_player == Board.PLAYER_O
    
    def test_make_invalid_move(self):
        """Test that invalid moves are rejected."""
        board = Board()
        board.make_move(0, 0)
        
        result = board.make_move(0, 0)  # Try to move on occupied cell
        assert result is False
        assert board.current_player == Board.PLAYER_O  # Turn shouldn't change
    
    def test_alternating_players(self):
        """Test that players alternate correctly."""
        board = Board()
        
        board.make_move(0, 0)
        assert board.current_player == Board.PLAYER_O
        
        board.make_move(0, 1)
        assert board.current_player == Board.PLAYER_X
        
        board.make_move(0, 2)
        assert board.current_player == Board.PLAYER_O
    
    def test_move_history(self):
        """Test that move history is tracked correctly."""
        board = Board()
        
        board.make_move(0, 0)
        board.make_move(1, 1)
        board.make_move(2, 2)
        
        assert len(board.move_history) == 3
        assert board.move_history[0] == (0, 0)
        assert board.move_history[1] == (1, 1)
        assert board.move_history[2] == (2, 2)


class TestUndoMove:
    """Tests for undo functionality."""
    
    def test_undo_single_move(self):
        """Test undoing a single move."""
        board = Board()
        board.make_move(1, 1)
        
        result = board.undo_move()
        
        assert result is True
        assert board.get_cell(1, 1) == Board.EMPTY
        assert board.current_player == Board.PLAYER_X
        assert len(board.move_history) == 0
    
    def test_undo_multiple_moves(self):
        """Test undoing multiple moves."""
        board = Board()
        board.make_move(0, 0)  # X moves, now O's turn
        board.make_move(1, 1)  # O moves, now X's turn
        board.make_move(2, 2)  # X moves, now O's turn
        
        # Undo X's last move - should go back to X's turn
        board.undo_move()
        assert board.get_cell(2, 2) == Board.EMPTY
        assert board.current_player == Board.PLAYER_X
        
        # Undo O's move - should go back to O's turn
        board.undo_move()
        assert board.get_cell(1, 1) == Board.EMPTY
        assert board.current_player == Board.PLAYER_O
    
    def test_undo_empty_board(self):
        """Test that undo on empty board returns False."""
        board = Board()
        result = board.undo_move()
        assert result is False


class TestWinDetection:
    """Tests for win condition detection."""
    
    def test_win_horizontal_top(self):
        """Test horizontal win on top row."""
        board = Board()
        board.make_move(0, 0)  # X
        board.make_move(1, 0)  # O
        board.make_move(0, 1)  # X
        board.make_move(1, 1)  # O
        board.make_move(0, 2)  # X wins
        
        assert board.check_winner() == Board.PLAYER_X
    
    def test_win_horizontal_middle(self):
        """Test horizontal win on middle row."""
        board = Board()
        board.make_move(1, 0)  # X
        board.make_move(0, 0)  # O
        board.make_move(1, 1)  # X
        board.make_move(0, 1)  # O
        board.make_move(1, 2)  # X wins
        
        assert board.check_winner() == Board.PLAYER_X
    
    def test_win_vertical(self):
        """Test vertical win."""
        board = Board()
        board.make_move(0, 0)  # X
        board.make_move(0, 1)  # O
        board.make_move(1, 0)  # X
        board.make_move(1, 1)  # O
        board.make_move(2, 0)  # X wins
        
        assert board.check_winner() == Board.PLAYER_X
    
    def test_win_diagonal_main(self):
        """Test diagonal win (top-left to bottom-right)."""
        board = Board()
        board.make_move(0, 0)  # X
        board.make_move(0, 1)  # O
        board.make_move(1, 1)  # X
        board.make_move(0, 2)  # O
        board.make_move(2, 2)  # X wins
        
        assert board.check_winner() == Board.PLAYER_X
    
    def test_win_diagonal_anti(self):
        """Test anti-diagonal win (top-right to bottom-left)."""
        board = Board()
        board.make_move(0, 2)  # X
        board.make_move(0, 0)  # O
        board.make_move(1, 1)  # X
        board.make_move(0, 1)  # O
        board.make_move(2, 0)  # X wins
        
        assert board.check_winner() == Board.PLAYER_X
    
    def test_o_wins(self):
        """Test that O can also win."""
        board = Board()
        board.make_move(0, 0)  # X
        board.make_move(1, 0)  # O
        board.make_move(0, 1)  # X
        board.make_move(1, 1)  # O
        board.make_move(2, 2)  # X
        board.make_move(1, 2)  # O wins
        
        assert board.check_winner() == Board.PLAYER_O
    
    def test_no_winner_incomplete_game(self):
        """Test that incomplete game has no winner."""
        board = Board()
        board.make_move(0, 0)  # X
        board.make_move(1, 1)  # O
        
        assert board.check_winner() is None


class TestDrawDetection:
    """Tests for draw detection."""
    
    def test_draw_full_board(self):
        """Test draw when board is full with no winner."""
        board = Board()
        # Create a draw scenario
        # X O X
        # X X O
        # O X O
        moves = [
            (0, 0), (0, 1), (0, 2),  # X, O, X
            (1, 1), (1, 0), (1, 2),  # X, X, O
            (2, 2), (2, 0), (2, 1)   # O, O, X
        ]
        for move in moves:
            board.make_move(*move)
        
        assert board.is_draw() is True
        assert board.check_winner() is None
    
    def test_not_draw_incomplete_game(self):
        """Test that incomplete game is not a draw."""
        board = Board()
        board.make_move(0, 0)
        
        assert board.is_draw() is False
    
    def test_not_draw_when_winner_exists(self):
        """Test that game with winner is not a draw."""
        board = Board()
        board.make_move(0, 0)  # X
        board.make_move(1, 0)  # O
        board.make_move(0, 1)  # X
        board.make_move(1, 1)  # O
        board.make_move(0, 2)  # X wins
        
        assert board.is_draw() is False


class TestGameOverDetection:
    """Tests for game over detection."""
    
    def test_game_over_with_winner(self):
        """Test game is over when there's a winner."""
        board = Board()
        board.make_move(0, 0)  # X
        board.make_move(1, 0)  # O
        board.make_move(0, 1)  # X
        board.make_move(1, 1)  # O
        board.make_move(0, 2)  # X wins
        
        assert board.is_game_over() is True
    
    def test_game_over_with_draw(self):
        """Test game is over when it's a draw."""
        board = Board()
        moves = [
            (0, 0), (0, 1), (0, 2),
            (1, 1), (1, 0), (1, 2),
            (2, 1), (2, 2), (2, 0)
        ]
        for move in moves:
            board.make_move(*move)
        
        assert board.is_game_over() is True
    
    def test_game_not_over(self):
        """Test game is not over when still in progress."""
        board = Board()
        board.make_move(0, 0)
        
        assert board.is_game_over() is False


class TestBoardCopy:
    """Tests for board copying."""
    
    def test_copy_creates_independent_board(self):
        """Test that copied board is independent."""
        board1 = Board()
        board1.make_move(0, 0)
        
        board2 = board1.copy()
        board2.make_move(1, 1)
        
        assert board1.get_cell(1, 1) == Board.EMPTY
        assert board2.get_cell(1, 1) == Board.PLAYER_O
        assert len(board1.move_history) == 1
        assert len(board2.move_history) == 2


class TestBoardReset:
    """Tests for board reset."""
    
    def test_reset_clears_board(self):
        """Test that reset clears the board."""
        board = Board()
        board.make_move(0, 0)
        board.make_move(1, 1)
        board.make_move(2, 2)
        
        board.reset()
        
        assert len(board.get_legal_moves()) == 9
        assert board.current_player == Board.PLAYER_X
        assert len(board.move_history) == 0
        assert board.check_winner() is None
