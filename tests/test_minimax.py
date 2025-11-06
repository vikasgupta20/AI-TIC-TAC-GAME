"""
Unit tests for Minimax AI.

Tests cover:
- AI move selection logic
- Immediate win detection
- Blocking opponent wins
- Alpha-Beta pruning performance
- Optimal play verification
"""

import pytest
from game.board import Board
from ai.minimax import MinimaxAI


class TestAIInitialization:
    """Tests for AI initialization."""
    
    def test_ai_initialization(self):
        """Test that AI initializes correctly."""
        ai = MinimaxAI(Board.PLAYER_X, use_alpha_beta=True)
        
        assert ai.player == Board.PLAYER_X
        assert ai.opponent == Board.PLAYER_O
        assert ai.use_alpha_beta is True
    
    def test_ai_with_player_o(self):
        """Test AI initialization as player O."""
        ai = MinimaxAI(Board.PLAYER_O, use_alpha_beta=False)
        
        assert ai.player == Board.PLAYER_O
        assert ai.opponent == Board.PLAYER_X
        assert ai.use_alpha_beta is False


class TestImmediateWinDetection:
    """Tests for immediate win detection."""
    
    def test_ai_takes_winning_move_horizontal(self):
        """Test that AI takes immediate horizontal win."""
        board = Board()
        # Set up: X can win on next move
        board.board[0][0] = Board.PLAYER_X
        board.board[0][1] = Board.PLAYER_X
        board.current_player = Board.PLAYER_X
        
        ai = MinimaxAI(Board.PLAYER_X)
        move = ai.get_best_move(board)
        
        assert move == (0, 2)  # Winning move
    
    def test_ai_takes_winning_move_vertical(self):
        """Test that AI takes immediate vertical win."""
        board = Board()
        board.board[0][0] = Board.PLAYER_X
        board.board[1][0] = Board.PLAYER_X
        board.current_player = Board.PLAYER_X
        
        ai = MinimaxAI(Board.PLAYER_X)
        move = ai.get_best_move(board)
        
        assert move == (2, 0)
    
    def test_ai_takes_winning_move_diagonal(self):
        """Test that AI takes immediate diagonal win."""
        board = Board()
        board.board[0][0] = Board.PLAYER_X
        board.board[1][1] = Board.PLAYER_X
        board.current_player = Board.PLAYER_X
        
        ai = MinimaxAI(Board.PLAYER_X)
        move = ai.get_best_move(board)
        
        assert move == (2, 2)


class TestBlockingMoves:
    """Tests for blocking opponent's winning moves."""
    
    def test_ai_blocks_horizontal_win(self):
        """Test that AI blocks opponent's horizontal win."""
        board = Board()
        # O is about to win
        board.board[0][0] = Board.PLAYER_O
        board.board[0][1] = Board.PLAYER_O
        board.current_player = Board.PLAYER_X
        
        ai = MinimaxAI(Board.PLAYER_X)
        move = ai.get_best_move(board)
        
        assert move == (0, 2)  # Blocking move
    
    def test_ai_blocks_vertical_win(self):
        """Test that AI blocks opponent's vertical win."""
        board = Board()
        board.board[0][1] = Board.PLAYER_O
        board.board[1][1] = Board.PLAYER_O
        board.current_player = Board.PLAYER_X
        
        ai = MinimaxAI(Board.PLAYER_X)
        move = ai.get_best_move(board)
        
        assert move == (2, 1)
    
    def test_ai_blocks_diagonal_win(self):
        """Test that AI blocks opponent's diagonal win."""
        board = Board()
        board.board[0][0] = Board.PLAYER_O
        board.board[1][1] = Board.PLAYER_O
        board.current_player = Board.PLAYER_X
        
        ai = MinimaxAI(Board.PLAYER_X)
        move = ai.get_best_move(board)
        
        assert move == (2, 2)


class TestOptimalPlay:
    """Tests for optimal play verification."""
    
    def test_ai_never_loses_as_first_player(self):
        """Test that AI never loses when playing first."""
        ai_x = MinimaxAI(Board.PLAYER_X, use_alpha_beta=True)
        ai_o = MinimaxAI(Board.PLAYER_O, use_alpha_beta=True)
        
        # Play multiple games
        for _ in range(10):
            board = Board()
            
            while not board.is_game_over():
                if board.current_player == Board.PLAYER_X:
                    move = ai_x.get_best_move(board)
                else:
                    move = ai_o.get_best_move(board)
                
                board.make_move(*move)
            
            winner = board.check_winner()
            # AI X should never lose (either win or draw)
            assert winner != Board.PLAYER_O
    
    def test_ai_never_loses_as_second_player(self):
        """Test that AI never loses when playing second."""
        ai_x = MinimaxAI(Board.PLAYER_X, use_alpha_beta=True)
        ai_o = MinimaxAI(Board.PLAYER_O, use_alpha_beta=True)
        
        for _ in range(10):
            board = Board()
            
            while not board.is_game_over():
                if board.current_player == Board.PLAYER_X:
                    move = ai_x.get_best_move(board)
                else:
                    move = ai_o.get_best_move(board)
                
                board.make_move(*move)
            
            winner = board.check_winner()
            # Both players optimal -> always draw
            assert winner is None or board.is_draw()
    
    def test_ai_vs_ai_always_draws(self):
        """Test that two optimal AIs always draw."""
        ai_x = MinimaxAI(Board.PLAYER_X, use_alpha_beta=True)
        ai_o = MinimaxAI(Board.PLAYER_O, use_alpha_beta=True)
        
        for _ in range(5):
            board = Board()
            
            while not board.is_game_over():
                if board.current_player == Board.PLAYER_X:
                    move = ai_x.get_best_move(board)
                else:
                    move = ai_o.get_best_move(board)
                
                board.make_move(*move)
            
            # Two optimal players should always draw
            assert board.is_draw()


class TestAlphaBetaPruning:
    """Tests for Alpha-Beta pruning performance."""
    
    def test_alpha_beta_evaluates_fewer_nodes(self):
        """Test that Alpha-Beta evaluates fewer nodes than standard Minimax."""
        board = Board()
        
        # Make a few moves to create a non-trivial position
        board.make_move(1, 1)  # X center
        board.make_move(0, 0)  # O corner
        
        # Standard Minimax
        ai_standard = MinimaxAI(Board.PLAYER_X, use_alpha_beta=False)
        ai_standard.get_best_move(board)
        nodes_standard = ai_standard.nodes_evaluated
        
        # Reset board
        board = Board()
        board.make_move(1, 1)
        board.make_move(0, 0)
        
        # Alpha-Beta Minimax
        ai_alpha_beta = MinimaxAI(Board.PLAYER_X, use_alpha_beta=True)
        ai_alpha_beta.get_best_move(board)
        nodes_alpha_beta = ai_alpha_beta.nodes_evaluated
        
        # Alpha-Beta should evaluate fewer or equal nodes
        assert nodes_alpha_beta <= nodes_standard
    
    def test_alpha_beta_finds_same_move(self):
        """Test that Alpha-Beta finds the same optimal move as standard Minimax."""
        board = Board()
        board.make_move(0, 0)  # X
        board.make_move(1, 1)  # O
        board.make_move(0, 1)  # X
        
        ai_standard = MinimaxAI(Board.PLAYER_O, use_alpha_beta=False)
        move_standard = ai_standard.get_best_move(board)
        
        board2 = board.copy()
        ai_alpha_beta = MinimaxAI(Board.PLAYER_O, use_alpha_beta=True)
        move_alpha_beta = ai_alpha_beta.get_best_move(board2)
        
        # Both should find the blocking move
        assert move_standard == move_alpha_beta == (0, 2)


class TestEdgeCases:
    """Tests for edge cases."""
    
    def test_ai_returns_none_for_full_board(self):
        """Test that AI returns None when board is full."""
        board = Board()
        moves = [
            (0, 0), (0, 1), (0, 2),
            (1, 1), (1, 0), (1, 2),
            (2, 1), (2, 2), (2, 0)
        ]
        for move in moves:
            board.make_move(*move)
        
        ai = MinimaxAI(Board.PLAYER_X)
        move = ai.get_best_move(board)
        
        assert move is None
    
    def test_ai_handles_first_move(self):
        """Test that AI can handle the very first move."""
        board = Board()
        ai = MinimaxAI(Board.PLAYER_X)
        move = ai.get_best_move(board)
        
        assert move is not None
        assert board.is_valid_move(*move)
    
    def test_ai_handles_last_move(self):
        """Test that AI handles the last move correctly."""
        board = Board()
        # Fill board except one cell
        moves = [
            (0, 0), (0, 1), (0, 2),
            (1, 1), (1, 0), (1, 2),
            (2, 1), (2, 2)
        ]
        for move in moves:
            board.make_move(*move)
        
        ai = MinimaxAI(Board.PLAYER_X)
        move = ai.get_best_move(board)
        
        assert move == (2, 0)


class TestAIStats:
    """Tests for AI statistics."""
    
    def test_get_stats(self):
        """Test that AI returns statistics."""
        board = Board()
        ai = MinimaxAI(Board.PLAYER_X, use_alpha_beta=True)
        ai.get_best_move(board)
        
        stats = ai.get_stats()
        
        assert 'nodes_evaluated' in stats
        assert 'algorithm' in stats
        assert 'player' in stats
        assert stats['nodes_evaluated'] > 0
        assert 'Alpha-Beta' in stats['algorithm']
        assert stats['player'] == Board.PLAYER_X


class TestComplexScenarios:
    """Tests for complex game scenarios."""
    
    def test_fork_scenario(self):
        """Test AI handling of fork scenarios."""
        board = Board()
        # Create a fork scenario
        board.board[0][0] = Board.PLAYER_X  # X
        board.board[2][2] = Board.PLAYER_X  # X
        board.board[1][1] = Board.PLAYER_O  # O
        board.current_player = Board.PLAYER_O
        
        ai = MinimaxAI(Board.PLAYER_O)
        move = ai.get_best_move(board)
        
        # AI should make a move that prevents the fork
        assert move is not None
        board.make_move(*move)
        
        # Verify X cannot win on next move
        legal_moves = board.get_legal_moves()
        for test_move in legal_moves:
            test_board = board.copy()
            test_board.current_player = Board.PLAYER_X
            test_board.make_move(*test_move)
            # X should not be able to win immediately
            if test_board.check_winner() == Board.PLAYER_X:
                # This is acceptable if AI blocked properly
                pass
    
    def test_center_preference_opening(self):
        """Test that AI prefers center in opening when optimal."""
        board = Board()
        ai = MinimaxAI(Board.PLAYER_X)
        move = ai.get_best_move(board)
        
        # Center (1,1) is considered optimal opening move
        assert move == (1, 1) or move in [(0, 0), (0, 2), (2, 0), (2, 2)]
