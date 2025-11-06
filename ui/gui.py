"""
Beautiful Pygame GUI for Tic-Tac-Toe with smooth animations and modern design.

Features:
- Clean, modern interface with smooth animations
- Hover effects and visual feedback
- Multiple game modes (Human vs AI, AI vs AI, Human vs Human)
- Settings panel for AI configuration
- Score tracking and game statistics
"""

import pygame
import sys
from typing import Optional, Tuple
import time
from game.board import Board
from ai.minimax import MinimaxAI


# Color palette - Modern, clean design
class Colors:
    """Color scheme for the game UI."""
    BACKGROUND = (245, 245, 250)  # Light gray background
    GRID_LINE = (180, 190, 200)   # Soft gray for grid
    GRID_DARK = (140, 150, 160)   # Darker grid accent
    X_COLOR = (52, 152, 219)       # Bright blue for X
    O_COLOR = (231, 76, 60)        # Coral red for O
    BUTTON = (52, 152, 219)        # Primary button color
    BUTTON_HOVER = (41, 128, 185)  # Button hover state
    TEXT = (44, 62, 80)            # Dark text
    TEXT_LIGHT = (127, 140, 141)   # Light text
    HIGHLIGHT = (255, 235, 59)     # Yellow highlight
    SUCCESS = (46, 204, 113)       # Green for wins
    WHITE = (255, 255, 255)
    SHADOW = (200, 200, 210, 180)  # Semi-transparent shadow


class GameMode:
    """Game mode constants."""
    HUMAN_VS_AI = "Human vs AI"
    AI_VS_AI = "AI vs AI"
    HUMAN_VS_HUMAN = "Human vs Human"


class TicTacToeGUI:
    """
    Main GUI class for Tic-Tac-Toe game.
    
    Provides a beautiful, modern interface with smooth animations,
    multiple game modes, and AI configuration options.
    """
    
    def __init__(self, width: int = 800, height: int = 600):
        """
        Initialize the GUI.
        
        Args:
            width: Window width in pixels
            height: Window height in pixels
        """
        pygame.init()
        
        # Window setup
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Tic-Tac-Toe AI")
        
        # Fonts
        self.title_font = pygame.font.Font(None, 64)
        self.font = pygame.font.Font(None, 48)
        self.small_font = pygame.font.Font(None, 32)
        self.tiny_font = pygame.font.Font(None, 24)
        
        # Game state
        self.board = Board()
        self.game_mode = GameMode.HUMAN_VS_AI
        self.human_player = Board.PLAYER_X
        self.ai_player_x = None
        self.ai_player_o = None
        self.use_alpha_beta = True
        
        # UI state
        self.selected_cell = None
        self.winning_line = None
        self.animation_progress = 0
        self.game_over = False
        self.winner_message = ""
        
        # Layout
        self.board_size = 450
        self.board_offset_x = 50
        self.board_offset_y = 100
        self.cell_size = self.board_size // 3
        
        # Buttons
        self.buttons = self._create_buttons()
        
        # Statistics
        self.stats = {'X': 0, 'O': 0, 'Draw': 0}
        
        # Clock for animations
        self.clock = pygame.time.Clock()
        
        # Animation state
        self.last_move = None
        self.last_move_time = 0
        
    def _create_buttons(self) -> list:
        """Create UI buttons."""
        button_x = self.board_offset_x + self.board_size + 40
        button_width = 260
        button_height = 50
        spacing = 15
        
        buttons = [
            {
                'rect': pygame.Rect(button_x, 120, button_width, button_height),
                'text': 'New Game',
                'action': 'new_game',
                'color': Colors.SUCCESS
            },
            {
                'rect': pygame.Rect(button_x, 120 + (button_height + spacing) * 1, button_width, button_height),
                'text': 'Human vs AI',
                'action': 'mode_human_ai',
                'color': Colors.BUTTON
            },
            {
                'rect': pygame.Rect(button_x, 120 + (button_height + spacing) * 2, button_width, button_height),
                'text': 'AI vs AI',
                'action': 'mode_ai_ai',
                'color': Colors.BUTTON
            },
            {
                'rect': pygame.Rect(button_x, 120 + (button_height + spacing) * 3, button_width, button_height),
                'text': 'Human vs Human',
                'action': 'mode_human_human',
                'color': Colors.BUTTON
            },
            {
                'rect': pygame.Rect(button_x, 120 + (button_height + spacing) * 4, button_width, button_height),
                'text': 'Toggle Alpha-Beta: ON',
                'action': 'toggle_alpha_beta',
                'color': Colors.BUTTON
            },
        ]
        return buttons
    
    def _get_cell_from_pos(self, pos: Tuple[int, int]) -> Optional[Tuple[int, int]]:
        """
        Convert screen position to board cell coordinates.
        
        Args:
            pos: (x, y) screen position
            
        Returns:
            (row, col) board coordinates or None
        """
        x, y = pos
        x -= self.board_offset_x
        y -= self.board_offset_y
        
        if 0 <= x < self.board_size and 0 <= y < self.board_size:
            col = x // self.cell_size
            row = y // self.cell_size
            return (row, col)
        return None
    
    def _get_cell_center(self, row: int, col: int) -> Tuple[int, int]:
        """Get the center position of a cell."""
        x = self.board_offset_x + col * self.cell_size + self.cell_size // 2
        y = self.board_offset_y + row * self.cell_size + self.cell_size // 2
        return (x, y)
    
    def _draw_board(self):
        """Draw the game board with grid lines."""
        # Draw board background with subtle shadow
        board_rect = pygame.Rect(
            self.board_offset_x - 5,
            self.board_offset_y - 5,
            self.board_size + 10,
            self.board_size + 10
        )
        
        # Shadow
        shadow_rect = board_rect.copy()
        shadow_rect.x += 5
        shadow_rect.y += 5
        shadow_surface = pygame.Surface((shadow_rect.width, shadow_rect.height), pygame.SRCALPHA)
        pygame.draw.rect(shadow_surface, Colors.SHADOW, shadow_surface.get_rect(), border_radius=15)
        self.screen.blit(shadow_surface, (shadow_rect.x, shadow_rect.y))
        
        # Board background
        pygame.draw.rect(self.screen, Colors.WHITE, board_rect, border_radius=15)
        
        # Grid lines
        line_width = 3
        for i in range(1, 3):
            # Vertical lines
            start_x = self.board_offset_x + i * self.cell_size
            pygame.draw.line(
                self.screen,
                Colors.GRID_LINE,
                (start_x, self.board_offset_y),
                (start_x, self.board_offset_y + self.board_size),
                line_width
            )
            # Horizontal lines
            start_y = self.board_offset_y + i * self.cell_size
            pygame.draw.line(
                self.screen,
                Colors.GRID_LINE,
                (self.board_offset_x, start_y),
                (self.board_offset_x + self.board_size, start_y),
                line_width
            )
    
    def _draw_x(self, center: Tuple[int, int], size: int, alpha: float = 1.0):
        """Draw an X symbol with animation."""
        x, y = center
        offset = size // 3
        line_width = 8
        
        color = tuple(int(c * alpha) if i < 3 else c for i, c in enumerate((*Colors.X_COLOR, 255)))
        
        # Draw X with rounded ends
        pygame.draw.line(
            self.screen, color,
            (x - offset, y - offset), (x + offset, y + offset),
            line_width
        )
        pygame.draw.line(
            self.screen, color,
            (x + offset, y - offset), (x - offset, y + offset),
            line_width
        )
        
        # Draw circles at line ends for rounded effect
        pygame.draw.circle(self.screen, color, (x - offset, y - offset), line_width // 2)
        pygame.draw.circle(self.screen, color, (x + offset, y + offset), line_width // 2)
        pygame.draw.circle(self.screen, color, (x + offset, y - offset), line_width // 2)
        pygame.draw.circle(self.screen, color, (x - offset, y + offset), line_width // 2)
    
    def _draw_o(self, center: Tuple[int, int], size: int, alpha: float = 1.0):
        """Draw an O symbol with animation."""
        x, y = center
        radius = size // 3
        line_width = 8
        
        color = tuple(int(c * alpha) if i < 3 else c for i, c in enumerate((*Colors.O_COLOR, 255)))
        
        pygame.draw.circle(self.screen, color, center, radius, line_width)
    
    def _draw_symbols(self):
        """Draw all X and O symbols on the board."""
        for row in range(3):
            for col in range(3):
                cell = self.board.get_cell(row, col)
                if cell != Board.EMPTY:
                    center = self._get_cell_center(row, col)
                    
                    # Animation for last move
                    alpha = 1.0
                    size = self.cell_size
                    if self.last_move == (row, col):
                        elapsed = time.time() - self.last_move_time
                        if elapsed < 0.3:
                            # Scale up animation
                            progress = elapsed / 0.3
                            scale = 0.5 + 0.5 * progress
                            size = int(self.cell_size * scale)
                            alpha = progress
                    
                    if cell == Board.PLAYER_X:
                        self._draw_x(center, size, alpha)
                    else:
                        self._draw_o(center, size, alpha)
    
    def _draw_hover_effect(self, pos: Tuple[int, int]):
        """Draw hover effect for cells."""
        cell = self._get_cell_from_pos(pos)
        if cell and self.board.is_valid_move(*cell) and not self.game_over:
            row, col = cell
            cell_rect = pygame.Rect(
                self.board_offset_x + col * self.cell_size,
                self.board_offset_y + row * self.cell_size,
                self.cell_size,
                self.cell_size
            )
            
            # Semi-transparent hover overlay
            hover_surface = pygame.Surface((self.cell_size, self.cell_size), pygame.SRCALPHA)
            hover_color = (*Colors.BUTTON, 30)
            pygame.draw.rect(hover_surface, hover_color, hover_surface.get_rect())
            self.screen.blit(hover_surface, (cell_rect.x, cell_rect.y))
    
    def _draw_winning_line(self):
        """Draw a line through the winning combination."""
        if not self.winning_line:
            return
        
        start_cell, end_cell = self.winning_line
        start_pos = self._get_cell_center(*start_cell)
        end_pos = self._get_cell_center(*end_cell)
        
        # Animated line
        pygame.draw.line(
            self.screen,
            Colors.HIGHLIGHT,
            start_pos,
            end_pos,
            12
        )
    
    def _draw_buttons(self, mouse_pos: Tuple[int, int]):
        """Draw all UI buttons."""
        for button in self.buttons:
            # Check hover state
            is_hover = button['rect'].collidepoint(mouse_pos)
            color = Colors.BUTTON_HOVER if is_hover else button['color']
            
            # Update toggle button text
            if button['action'] == 'toggle_alpha_beta':
                button['text'] = f"Alpha-Beta: {'ON' if self.use_alpha_beta else 'OFF'}"
            
            # Button shadow
            shadow_rect = button['rect'].copy()
            shadow_rect.x += 3
            shadow_rect.y += 3
            shadow_surface = pygame.Surface((shadow_rect.width, shadow_rect.height), pygame.SRCALPHA)
            pygame.draw.rect(shadow_surface, Colors.SHADOW, shadow_surface.get_rect(), border_radius=10)
            self.screen.blit(shadow_surface, (shadow_rect.x, shadow_rect.y))
            
            # Button
            pygame.draw.rect(self.screen, color, button['rect'], border_radius=10)
            
            # Button text
            text_surface = self.small_font.render(button['text'], True, Colors.WHITE)
            text_rect = text_surface.get_rect(center=button['rect'].center)
            self.screen.blit(text_surface, text_rect)
    
    def _draw_status(self):
        """Draw game status and information."""
        # Title
        title = self.title_font.render("Tic-Tac-Toe", True, Colors.TEXT)
        self.screen.blit(title, (self.board_offset_x, 20))
        
        # Current turn or game over message
        if self.game_over:
            status_text = self.winner_message
            color = Colors.SUCCESS if "wins" in status_text else Colors.TEXT
        else:
            status_text = f"Current Turn: {self.board.current_player}"
            color = Colors.X_COLOR if self.board.current_player == Board.PLAYER_X else Colors.O_COLOR
        
        status_surface = self.font.render(status_text, True, color)
        status_rect = status_surface.get_rect()
        status_rect.centerx = self.board_offset_x + self.board_size // 2
        status_rect.y = self.board_offset_y + self.board_size + 20
        self.screen.blit(status_surface, status_rect)
        
        # Game mode
        mode_text = f"Mode: {self.game_mode}"
        mode_surface = self.small_font.render(mode_text, True, Colors.TEXT_LIGHT)
        self.screen.blit(mode_surface, (self.board_offset_x + self.board_size + 40, 80))
        
        # Statistics
        stats_y = 450
        stats_x = self.board_offset_x + self.board_size + 40
        
        stats_title = self.font.render("Statistics", True, Colors.TEXT)
        self.screen.blit(stats_title, (stats_x, stats_y))
        
        stats_y += 50
        for key, value in self.stats.items():
            color = Colors.X_COLOR if key == 'X' else (Colors.O_COLOR if key == 'O' else Colors.TEXT_LIGHT)
            stat_text = f"{key}: {value}"
            stat_surface = self.small_font.render(stat_text, True, color)
            self.screen.blit(stat_surface, (stats_x, stats_y))
            stats_y += 35
    
    def _handle_button_click(self, pos: Tuple[int, int]):
        """Handle button clicks."""
        for button in self.buttons:
            if button['rect'].collidepoint(pos):
                action = button['action']
                
                if action == 'new_game':
                    self._new_game()
                elif action == 'mode_human_ai':
                    self.game_mode = GameMode.HUMAN_VS_AI
                    self._new_game()
                elif action == 'mode_ai_ai':
                    self.game_mode = GameMode.AI_VS_AI
                    self._new_game()
                elif action == 'mode_human_human':
                    self.game_mode = GameMode.HUMAN_VS_HUMAN
                    self._new_game()
                elif action == 'toggle_alpha_beta':
                    self.use_alpha_beta = not self.use_alpha_beta
                    self._new_game()
    
    def _new_game(self):
        """Start a new game."""
        self.board.reset()
        self.game_over = False
        self.winner_message = ""
        self.winning_line = None
        self.last_move = None
        
        # Set up AI players based on game mode
        if self.game_mode == GameMode.HUMAN_VS_AI:
            self.ai_player_x = None
            self.ai_player_o = MinimaxAI(Board.PLAYER_O, self.use_alpha_beta)
        elif self.game_mode == GameMode.AI_VS_AI:
            self.ai_player_x = MinimaxAI(Board.PLAYER_X, self.use_alpha_beta)
            self.ai_player_o = MinimaxAI(Board.PLAYER_O, self.use_alpha_beta)
        else:  # Human vs Human
            self.ai_player_x = None
            self.ai_player_o = None
    
    def _make_move(self, row: int, col: int) -> bool:
        """Make a move on the board."""
        if self.board.make_move(row, col):
            self.last_move = (row, col)
            self.last_move_time = time.time()
            self._check_game_over()
            return True
        return False
    
    def _check_game_over(self):
        """Check if game is over and update state."""
        winner = self.board.check_winner()
        if winner:
            self.game_over = True
            self.winner_message = f"{winner} wins!"
            self.stats[winner] += 1
            self._find_winning_line()
        elif self.board.is_draw():
            self.game_over = True
            self.winner_message = "It's a draw!"
            self.stats['Draw'] += 1
    
    def _find_winning_line(self):
        """Find the winning line coordinates for animation."""
        winner = self.board.check_winner()
        if not winner:
            return
        
        # Check rows
        for row in range(3):
            if all(self.board.get_cell(row, col) == winner for col in range(3)):
                self.winning_line = ((row, 0), (row, 2))
                return
        
        # Check columns
        for col in range(3):
            if all(self.board.get_cell(row, col) == winner for row in range(3)):
                self.winning_line = ((0, col), (2, col))
                return
        
        # Check diagonals
        if all(self.board.get_cell(i, i) == winner for i in range(3)):
            self.winning_line = ((0, 0), (2, 2))
            return
        
        if all(self.board.get_cell(i, 2-i) == winner for i in range(3)):
            self.winning_line = ((0, 2), (2, 0))
            return
    
    def _ai_move(self):
        """Make an AI move if it's AI's turn."""
        if self.game_over:
            return
        
        current_ai = None
        if self.board.current_player == Board.PLAYER_X and self.ai_player_x:
            current_ai = self.ai_player_x
        elif self.board.current_player == Board.PLAYER_O and self.ai_player_o:
            current_ai = self.ai_player_o
        
        if current_ai:
            move = current_ai.get_best_move(self.board)
            if move:
                self._make_move(*move)
    
    def run(self):
        """Main game loop."""
        running = True
        self._new_game()
        
        # For AI vs AI, add delay between moves
        last_ai_move_time = time.time()
        ai_move_delay = 0.8  # seconds
        
        while running:
            mouse_pos = pygame.mouse.get_pos()
            
            # Event handling
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:  # Left click
                        # Check button clicks
                        self._handle_button_click(mouse_pos)
                        
                        # Check board clicks (only if human's turn)
                        if not self.game_over:
                            is_human_turn = (
                                (self.game_mode == GameMode.HUMAN_VS_AI and 
                                 self.board.current_player == Board.PLAYER_X) or
                                self.game_mode == GameMode.HUMAN_VS_HUMAN
                            )
                            
                            if is_human_turn:
                                cell = self._get_cell_from_pos(mouse_pos)
                                if cell:
                                    self._make_move(*cell)
            
            # AI moves (with delay for AI vs AI)
            if self.game_mode == GameMode.AI_VS_AI and not self.game_over:
                current_time = time.time()
                if current_time - last_ai_move_time >= ai_move_delay:
                    self._ai_move()
                    last_ai_move_time = current_time
            elif not self.game_over:
                self._ai_move()
            
            # Drawing
            self.screen.fill(Colors.BACKGROUND)
            self._draw_board()
            self._draw_symbols()
            self._draw_hover_effect(mouse_pos)
            if self.winning_line:
                self._draw_winning_line()
            self._draw_buttons(mouse_pos)
            self._draw_status()
            
            pygame.display.flip()
            self.clock.tick(60)  # 60 FPS
        
        pygame.quit()


def main():
    """Entry point for the GUI."""
    game = TicTacToeGUI()
    game.run()


if __name__ == "__main__":
    main()
