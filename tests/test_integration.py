"""
Integration tests for the full game flow.

Tests complete game scenarios with different modes and configurations.
"""

import pytest
from game.board import Board
from ai.minimax import MinimaxAI


class TestGameIntegration:
    """Integration tests for complete games."""
    
    def test_complete_game_human_simulation(self):
        """Test a complete game with simulated human moves."""
        board = Board()
        
        # Simulate a game
        moves = [
            (0, 0),  # X
            (1, 1),  # O
            (0, 1),  # X
            (2, 2),  # O
            (0, 2),  # X wins
        ]
        
        for i, move in enumerate(moves):
            assert board.make_move(*move) is True
            
            if i == len(moves) - 1:
                assert board.check_winner() == Board.PLAYER_X
                assert board.is_game_over() is True
    
    def test_ai_vs_ai_100_games(self):
        """Test 100 AI vs AI games - all should be draws with optimal play."""
        draw_count = 0
        total_games = 100
        
        for _ in range(total_games):
            board = Board()
            ai_x = MinimaxAI(Board.PLAYER_X, use_alpha_beta=True)
            ai_o = MinimaxAI(Board.PLAYER_O, use_alpha_beta=True)
            
            while not board.is_game_over():
                if board.current_player == Board.PLAYER_X:
                    move = ai_x.get_best_move(board)
                else:
                    move = ai_o.get_best_move(board)
                
                board.make_move(*move)
            
            if board.is_draw():
                draw_count += 1
        
        # All games should be draws with optimal play
        assert draw_count == total_games
    
    def test_ai_vs_random_never_loses(self):
        """Test that AI never loses against random moves."""
        import random
        
        for _ in range(20):
            board = Board()
            ai = MinimaxAI(Board.PLAYER_O, use_alpha_beta=True)
            
            while not board.is_game_over():
                if board.current_player == Board.PLAYER_X:
                    # Random move for X
                    legal_moves = board.get_legal_moves()
                    move = random.choice(legal_moves)
                else:
                    # AI move for O
                    move = ai.get_best_move(board)
                
                board.make_move(*move)
            
            winner = board.check_winner()
            # AI should never lose
            assert winner != Board.PLAYER_X


class TestPerformance:
    """Performance and efficiency tests."""
    
    def test_alpha_beta_performance_advantage(self):
        """Test that Alpha-Beta is more efficient than standard Minimax."""
        board = Board()
        board.make_move(1, 1)  # X center
        
        # Standard Minimax
        ai_standard = MinimaxAI(Board.PLAYER_O, use_alpha_beta=False)
        ai_standard.get_best_move(board)
        nodes_standard = ai_standard.nodes_evaluated
        
        # Alpha-Beta
        board2 = Board()
        board2.make_move(1, 1)
        ai_alpha_beta = MinimaxAI(Board.PLAYER_O, use_alpha_beta=True)
        ai_alpha_beta.get_best_move(board2)
        nodes_alpha_beta = ai_alpha_beta.nodes_evaluated
        
        # Alpha-Beta should evaluate fewer nodes
        assert nodes_alpha_beta <= nodes_standard
        
        # Calculate improvement
        if nodes_standard > 0:
            improvement = (nodes_standard - nodes_alpha_beta) / nodes_standard * 100
            print(f"\nAlpha-Beta improvement: {improvement:.1f}% fewer nodes")


class TestGameModes:
    """Tests for different game modes."""
    
    def test_human_vs_ai_mode_setup(self):
        """Test setting up human vs AI mode."""
        board = Board()
        ai = MinimaxAI(Board.PLAYER_O, use_alpha_beta=True)
        
        # Human makes first move
        board.make_move(1, 1)
        
        # AI responds
        move = ai.get_best_move(board)
        assert move is not None
        board.make_move(*move)
        
        assert len(board.move_history) == 2
    
    def test_ai_vs_ai_mode_complete_game(self):
        """Test complete AI vs AI game."""
        board = Board()
        ai_x = MinimaxAI(Board.PLAYER_X, use_alpha_beta=True)
        ai_o = MinimaxAI(Board.PLAYER_O, use_alpha_beta=True)
        
        moves_made = 0
        while not board.is_game_over():
            if board.current_player == Board.PLAYER_X:
                move = ai_x.get_best_move(board)
            else:
                move = ai_o.get_best_move(board)
            
            board.make_move(*move)
            moves_made += 1
        
        # Game should end (draw or win)
        assert board.is_game_over()
        assert moves_made <= 9


class TestBoardStatePersistence:
    """Tests for board state management."""
    
    def test_board_copy_independence(self):
        """Test that board copies are independent."""
        board1 = Board()
        board1.make_move(0, 0)
        board1.make_move(1, 1)
        
        board2 = board1.copy()
        board2.make_move(2, 2)
        
        # board1 should not be affected by board2's move
        assert board1.get_cell(2, 2) == Board.EMPTY
        assert board2.get_cell(2, 2) == Board.PLAYER_X
    
    def test_multiple_games_independent(self):
        """Test that multiple game instances are independent."""
        board1 = Board()
        board2 = Board()
        
        board1.make_move(0, 0)
        
        # board2 should not be affected
        assert board2.get_cell(0, 0) == Board.EMPTY
        assert board1.get_cell(0, 0) == Board.PLAYER_X


class TestErrorHandling:
    """Tests for error handling and edge cases."""
    
    def test_invalid_move_doesnt_crash(self):
        """Test that invalid moves don't crash the game."""
        board = Board()
        
        # Try invalid moves
        assert board.make_move(-1, 0) is False
        assert board.make_move(3, 3) is False
        
        # Board should still be valid
        assert len(board.get_legal_moves()) == 9
    
    def test_move_on_game_over_board(self):
        """Test making moves after game is over."""
        board = Board()
        
        # Complete a game
        moves = [
            (0, 0), (1, 0), (0, 1),
            (1, 1), (0, 2)  # X wins
        ]
        
        for move in moves:
            board.make_move(*move)
        
        assert board.is_game_over()
        
        # Try to make another move
        result = board.make_move(2, 2)
        # Move should succeed (no explicit prevention in board class)
        # but game is already over
        assert board.check_winner() == Board.PLAYER_X


class TestSpecificScenarios:
    """Tests for specific game scenarios."""
    
    def test_immediate_win_vs_block(self):
        """Test that AI prioritizes winning over blocking."""
        board = Board()
        
        # Set up: X can win, and O can also create a threat
        board.board[0][0] = Board.PLAYER_X
        board.board[0][1] = Board.PLAYER_X
        board.board[1][0] = Board.PLAYER_O
        board.board[1][1] = Board.PLAYER_O
        board.current_player = Board.PLAYER_X
        
        ai = MinimaxAI(Board.PLAYER_X)
        move = ai.get_best_move(board)
        
        # AI should take the win
        assert move == (0, 2)
    
    def test_forced_draw_scenario(self):
        """Test a scenario that should result in a draw."""
        board = Board()
        ai_x = MinimaxAI(Board.PLAYER_X)
        ai_o = MinimaxAI(Board.PLAYER_O)
        
        while not board.is_game_over():
            if board.current_player == Board.PLAYER_X:
                move = ai_x.get_best_move(board)
            else:
                move = ai_o.get_best_move(board)
            
            board.make_move(*move)
        
        # With optimal play, should be a draw
        assert board.is_draw()
        assert board.check_winner() is None
