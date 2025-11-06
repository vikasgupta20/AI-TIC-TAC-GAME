"""
Minimax AI implementation with Alpha-Beta pruning for Tic-Tac-Toe.

This module provides an AI agent that uses the Minimax algorithm with
optional Alpha-Beta pruning to select optimal moves.
"""

from typing import Tuple, Optional
import math
from game.board import Board


class MinimaxAI:
    """
    AI agent that uses Minimax algorithm to play Tic-Tac-Toe optimally.
    
    Attributes:
        player (str): The player symbol this AI controls ('X' or 'O')
        use_alpha_beta (bool): Whether to use Alpha-Beta pruning
        max_depth (int): Maximum search depth (None for unlimited)
        nodes_evaluated (int): Counter for nodes evaluated (for performance analysis)
    """
    
    def __init__(self, player: str, use_alpha_beta: bool = True, max_depth: Optional[int] = None):
        """
        Initialize the Minimax AI.
        
        Args:
            player: Player symbol ('X' or 'O')
            use_alpha_beta: Enable Alpha-Beta pruning for better performance
            max_depth: Maximum search depth (None for full search)
        """
        self.player = player
        self.opponent = Board.PLAYER_O if player == Board.PLAYER_X else Board.PLAYER_X
        self.use_alpha_beta = use_alpha_beta
        self.max_depth = max_depth
        self.nodes_evaluated = 0
    
    def get_best_move(self, board: Board) -> Optional[Tuple[int, int]]:
        """
        Find the best move for the current board state.
        
        Args:
            board: Current game board
            
        Returns:
            (row, col) tuple for the best move, or None if no moves available
        """
        self.nodes_evaluated = 0
        legal_moves = board.get_legal_moves()
        
        if not legal_moves:
            return None
        
        # Quick win: check for immediate winning move
        for move in legal_moves:
            test_board = board.copy()
            test_board.make_move(*move)
            if test_board.check_winner() == self.player:
                return move
        
        # Block opponent's winning move
        for move in legal_moves:
            test_board = board.copy()
            # Temporarily set opponent as current player
            original_player = test_board.current_player
            test_board.current_player = self.opponent
            test_board.make_move(*move)
            if test_board.check_winner() == self.opponent:
                return move
        
        # Use Minimax for optimal play
        best_move = None
        best_score = -math.inf
        
        for move in legal_moves:
            test_board = board.copy()
            test_board.make_move(*move)
            
            if self.use_alpha_beta:
                score = self._minimax_alpha_beta(
                    test_board, 
                    depth=0, 
                    is_maximizing=False,
                    alpha=-math.inf,
                    beta=math.inf
                )
            else:
                score = self._minimax(test_board, depth=0, is_maximizing=False)
            
            if score > best_score:
                best_score = score
                best_move = move
        
        return best_move
    
    def _minimax(self, board: Board, depth: int, is_maximizing: bool) -> float:
        """
        Standard Minimax algorithm.
        
        Args:
            board: Current board state
            depth: Current search depth
            is_maximizing: True if maximizing player's turn
            
        Returns:
            Evaluation score for this position
        """
        self.nodes_evaluated += 1
        
        # Check terminal conditions
        winner = board.check_winner()
        if winner == self.player:
            return 10 - depth  # Prefer faster wins
        elif winner == self.opponent:
            return -10 + depth  # Prefer slower losses
        elif board.is_draw():
            return 0
        
        # Check depth limit
        if self.max_depth is not None and depth >= self.max_depth:
            return self._evaluate_position(board)
        
        legal_moves = board.get_legal_moves()
        
        if is_maximizing:
            max_score = -math.inf
            for move in legal_moves:
                test_board = board.copy()
                test_board.make_move(*move)
                score = self._minimax(test_board, depth + 1, False)
                max_score = max(max_score, score)
            return max_score
        else:
            min_score = math.inf
            for move in legal_moves:
                test_board = board.copy()
                test_board.make_move(*move)
                score = self._minimax(test_board, depth + 1, True)
                min_score = min(min_score, score)
            return min_score
    
    def _minimax_alpha_beta(
        self, 
        board: Board, 
        depth: int, 
        is_maximizing: bool,
        alpha: float,
        beta: float
    ) -> float:
        """
        Minimax algorithm with Alpha-Beta pruning.
        
        Alpha-Beta pruning eliminates branches that cannot influence the final decision,
        significantly reducing the number of nodes evaluated.
        
        Args:
            board: Current board state
            depth: Current search depth
            is_maximizing: True if maximizing player's turn
            alpha: Best value for maximizer found so far
            beta: Best value for minimizer found so far
            
        Returns:
            Evaluation score for this position
        """
        self.nodes_evaluated += 1
        
        # Check terminal conditions
        winner = board.check_winner()
        if winner == self.player:
            return 10 - depth  # Prefer faster wins
        elif winner == self.opponent:
            return -10 + depth  # Prefer slower losses
        elif board.is_draw():
            return 0
        
        # Check depth limit
        if self.max_depth is not None and depth >= self.max_depth:
            return self._evaluate_position(board)
        
        legal_moves = board.get_legal_moves()
        
        if is_maximizing:
            max_score = -math.inf
            for move in legal_moves:
                test_board = board.copy()
                test_board.make_move(*move)
                score = self._minimax_alpha_beta(test_board, depth + 1, False, alpha, beta)
                max_score = max(max_score, score)
                alpha = max(alpha, score)
                if beta <= alpha:
                    break  # Beta cutoff
            return max_score
        else:
            min_score = math.inf
            for move in legal_moves:
                test_board = board.copy()
                test_board.make_move(*move)
                score = self._minimax_alpha_beta(test_board, depth + 1, True, alpha, beta)
                min_score = min(min_score, score)
                beta = min(beta, score)
                if beta <= alpha:
                    break  # Alpha cutoff
            return min_score
    
    def _evaluate_position(self, board: Board) -> float:
        """
        Heuristic evaluation for non-terminal positions.
        
        This is used when depth limit is reached. For Tic-Tac-Toe,
        a simple heuristic based on potential winning lines.
        
        Args:
            board: Board to evaluate
            
        Returns:
            Heuristic score
        """
        score = 0
        
        # Check all lines (rows, columns, diagonals)
        lines = []
        
        # Rows and columns
        for i in range(board.size):
            lines.append([board.board[i][j] for j in range(board.size)])
            lines.append([board.board[j][i] for j in range(board.size)])
        
        # Diagonals
        lines.append([board.board[i][i] for i in range(board.size)])
        lines.append([board.board[i][board.size-1-i] for i in range(board.size)])
        
        # Evaluate each line
        for line in lines:
            player_count = line.count(self.player)
            opponent_count = line.count(self.opponent)
            empty_count = line.count(Board.EMPTY)
            
            # Line is still winnable for player
            if opponent_count == 0 and player_count > 0:
                score += player_count
            # Line is still winnable for opponent
            elif player_count == 0 and opponent_count > 0:
                score -= opponent_count
        
        return score
    
    def get_stats(self) -> dict:
        """
        Get statistics about the last move calculation.
        
        Returns:
            Dictionary with performance statistics
        """
        return {
            'nodes_evaluated': self.nodes_evaluated,
            'algorithm': 'Minimax with Alpha-Beta' if self.use_alpha_beta else 'Standard Minimax',
            'player': self.player
        }
