"""
Board representation and game logic for Tic-Tac-Toe.

This module provides the core game mechanics including move validation,
win/draw detection, and board state management.
"""

from typing import List, Tuple, Optional
from copy import deepcopy


class Board:
    """
    Represents a Tic-Tac-Toe board and implements game rules.
    
    Attributes:
        size (int): Board dimension (default 3x3)
        board (List[List[str]]): 2D array representing board state
        current_player (str): Current player ('X' or 'O')
        move_history (List[Tuple[int, int]]): History of moves made
    """
    
    EMPTY = ' '
    PLAYER_X = 'X'
    PLAYER_O = 'O'
    
    def __init__(self, size: int = 3):
        """
        Initialize a new board.
        
        Args:
            size: Dimension of the board (default 3 for 3x3)
        """
        self.size = size
        self.board = [[self.EMPTY for _ in range(size)] for _ in range(size)]
        self.current_player = self.PLAYER_X
        self.move_history = []
    
    def copy(self) -> 'Board':
        """Create a deep copy of the board."""
        new_board = Board(self.size)
        new_board.board = deepcopy(self.board)
        new_board.current_player = self.current_player
        new_board.move_history = self.move_history.copy()
        return new_board
    
    def get_legal_moves(self) -> List[Tuple[int, int]]:
        """
        Get all legal moves on the current board.
        
        Returns:
            List of (row, col) tuples representing empty cells
        """
        moves = []
        for row in range(self.size):
            for col in range(self.size):
                if self.board[row][col] == self.EMPTY:
                    moves.append((row, col))
        return moves
    
    def is_valid_move(self, row: int, col: int) -> bool:
        """
        Check if a move is valid.
        
        Args:
            row: Row index (0-based)
            col: Column index (0-based)
            
        Returns:
            True if move is legal, False otherwise
        """
        return (0 <= row < self.size and 
                0 <= col < self.size and 
                self.board[row][col] == self.EMPTY)
    
    def make_move(self, row: int, col: int) -> bool:
        """
        Make a move on the board.
        
        Args:
            row: Row index (0-based)
            col: Column index (0-based)
            
        Returns:
            True if move was successful, False otherwise
        """
        if not self.is_valid_move(row, col):
            return False
        
        self.board[row][col] = self.current_player
        self.move_history.append((row, col))
        self.current_player = self.PLAYER_O if self.current_player == self.PLAYER_X else self.PLAYER_X
        return True
    
    def undo_move(self) -> bool:
        """
        Undo the last move.
        
        Returns:
            True if undo was successful, False if no moves to undo
        """
        if not self.move_history:
            return False
        
        row, col = self.move_history.pop()
        self.board[row][col] = self.EMPTY
        self.current_player = self.PLAYER_O if self.current_player == self.PLAYER_X else self.PLAYER_X
        return True
    
    def check_winner(self) -> Optional[str]:
        """
        Check if there is a winner.
        
        Returns:
            'X' if X wins, 'O' if O wins, None if no winner
        """
        # Check rows
        for row in range(self.size):
            if self.board[row][0] != self.EMPTY and \
               all(self.board[row][col] == self.board[row][0] for col in range(self.size)):
                return self.board[row][0]
        
        # Check columns
        for col in range(self.size):
            if self.board[0][col] != self.EMPTY and \
               all(self.board[row][col] == self.board[0][col] for row in range(self.size)):
                return self.board[0][col]
        
        # Check main diagonal (top-left to bottom-right)
        if self.board[0][0] != self.EMPTY and \
           all(self.board[i][i] == self.board[0][0] for i in range(self.size)):
            return self.board[0][0]
        
        # Check anti-diagonal (top-right to bottom-left)
        if self.board[0][self.size-1] != self.EMPTY and \
           all(self.board[i][self.size-1-i] == self.board[0][self.size-1] for i in range(self.size)):
            return self.board[0][self.size-1]
        
        return None
    
    def is_draw(self) -> bool:
        """
        Check if the game is a draw.
        
        Returns:
            True if board is full and no winner, False otherwise
        """
        return len(self.get_legal_moves()) == 0 and self.check_winner() is None
    
    def is_game_over(self) -> bool:
        """
        Check if the game is over (win or draw).
        
        Returns:
            True if game is over, False otherwise
        """
        return self.check_winner() is not None or self.is_draw()
    
    def get_cell(self, row: int, col: int) -> str:
        """
        Get the content of a cell.
        
        Args:
            row: Row index (0-based)
            col: Column index (0-based)
            
        Returns:
            Cell content ('X', 'O', or ' ')
        """
        if 0 <= row < self.size and 0 <= col < self.size:
            return self.board[row][col]
        return self.EMPTY
    
    def reset(self):
        """Reset the board to initial state."""
        self.board = [[self.EMPTY for _ in range(self.size)] for _ in range(self.size)]
        self.current_player = self.PLAYER_X
        self.move_history = []
    
    def __str__(self) -> str:
        """String representation of the board."""
        lines = []
        for i, row in enumerate(self.board):
            lines.append(' | '.join(cell if cell != self.EMPTY else ' ' for cell in row))
            if i < self.size - 1:
                lines.append('-' * (self.size * 4 - 1))
        return '\n'.join(lines)
