"""
Command-line interface for Tic-Tac-Toe with color support and clean formatting.

Provides a simple, intuitive terminal-based interface for playing the game.
"""

import sys
from typing import Optional
from game.board import Board
from ai.minimax import MinimaxAI


# ANSI color codes for terminal output
class TermColors:
    """Terminal color codes for better visualization."""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


class TicTacToeCLI:
    """
    Command-line interface for Tic-Tac-Toe game.
    
    Provides an interactive terminal-based UI with color support,
    multiple game modes, and AI configuration options.
    """
    
    def __init__(self):
        """Initialize the CLI game."""
        self.board = Board()
        self.game_mode = None
        self.ai_player_x = None
        self.ai_player_o = None
        self.use_alpha_beta = True
        self.stats = {'X': 0, 'O': 0, 'Draw': 0}
    
    def clear_screen(self):
        """Clear the terminal screen."""
        print('\033[2J\033[H', end='')
    
    def print_colored(self, text: str, color: str = TermColors.ENDC):
        """Print colored text."""
        print(f"{color}{text}{TermColors.ENDC}")
    
    def print_header(self):
        """Print the game header."""
        self.print_colored("\n" + "=" * 50, TermColors.CYAN)
        self.print_colored("          TIC-TAC-TOE AI GAME", TermColors.BOLD + TermColors.HEADER)
        self.print_colored("=" * 50 + "\n", TermColors.CYAN)
    
    def print_board(self):
        """Print the current board state with colors."""
        print()
        for i, row in enumerate(self.board.board):
            # Print row with colors
            row_str = " "
            for j, cell in enumerate(row):
                if cell == Board.PLAYER_X:
                    row_str += f"{TermColors.BLUE}{TermColors.BOLD}X{TermColors.ENDC}"
                elif cell == Board.PLAYER_O:
                    row_str += f"{TermColors.RED}{TermColors.BOLD}O{TermColors.ENDC}"
                else:
                    # Show position number
                    pos = i * 3 + j + 1
                    row_str += f"{TermColors.YELLOW}{pos}{TermColors.ENDC}"
                
                if j < 2:
                    row_str += " │ "
            
            print(row_str)
            
            # Print separator
            if i < 2:
                print(" ───┼───┼───")
        print()
    
    def print_stats(self):
        """Print game statistics."""
        print()
        self.print_colored("Statistics:", TermColors.BOLD)
        self.print_colored(f"  X Wins: {self.stats['X']}", TermColors.BLUE)
        self.print_colored(f"  O Wins: {self.stats['O']}", TermColors.RED)
        self.print_colored(f"  Draws:  {self.stats['Draw']}", TermColors.YELLOW)
        print()
    
    def get_game_mode(self):
        """Get game mode from user."""
        self.clear_screen()
        self.print_header()
        
        print("Select Game Mode:")
        print("  1. Human vs AI")
        print("  2. AI vs AI")
        print("  3. Human vs Human")
        print()
        
        while True:
            try:
                choice = input("Enter choice (1-3): ").strip()
                if choice == '1':
                    self.game_mode = "human_vs_ai"
                    break
                elif choice == '2':
                    self.game_mode = "ai_vs_ai"
                    break
                elif choice == '3':
                    self.game_mode = "human_vs_human"
                    break
                else:
                    self.print_colored("Invalid choice. Please enter 1, 2, or 3.", TermColors.RED)
            except (EOFError, KeyboardInterrupt):
                print("\nExiting...")
                sys.exit(0)
    
    def get_ai_settings(self):
        """Get AI configuration from user."""
        print("\nAI Settings:")
        print("  1. Use Alpha-Beta Pruning (Recommended)")
        print("  2. Use Standard Minimax")
        print()
        
        try:
            choice = input("Enter choice (1-2, default 1): ").strip()
            self.use_alpha_beta = choice != '2'
            
            mode_text = "Alpha-Beta Pruning" if self.use_alpha_beta else "Standard Minimax"
            self.print_colored(f"Using: {mode_text}", TermColors.GREEN)
        except (EOFError, KeyboardInterrupt):
            print("\nExiting...")
            sys.exit(0)
    
    def setup_game(self):
        """Set up a new game based on selected mode."""
        self.board.reset()
        
        if self.game_mode == "human_vs_ai":
            self.ai_player_x = None
            self.ai_player_o = MinimaxAI(Board.PLAYER_O, self.use_alpha_beta)
            self.print_colored("\nYou are X, AI is O", TermColors.CYAN)
        elif self.game_mode == "ai_vs_ai":
            self.ai_player_x = MinimaxAI(Board.PLAYER_X, self.use_alpha_beta)
            self.ai_player_o = MinimaxAI(Board.PLAYER_O, self.use_alpha_beta)
            self.print_colored("\nAI vs AI mode - Watch the game!", TermColors.CYAN)
        else:  # human_vs_human
            self.ai_player_x = None
            self.ai_player_o = None
            self.print_colored("\nTwo player mode", TermColors.CYAN)
    
    def get_human_move(self) -> Optional[tuple]:
        """
        Get move from human player.
        
        Returns:
            (row, col) tuple or None for quit
        """
        legal_moves = self.board.get_legal_moves()
        
        print(f"\n{TermColors.BOLD}Current Player: ", end='')
        if self.board.current_player == Board.PLAYER_X:
            print(f"{TermColors.BLUE}X{TermColors.ENDC}")
        else:
            print(f"{TermColors.RED}O{TermColors.ENDC}")
        
        print("Enter position (1-9) or 'q' to quit:")
        
        while True:
            try:
                choice = input("> ").strip().lower()
                
                if choice == 'q':
                    return None
                
                try:
                    pos = int(choice)
                    if 1 <= pos <= 9:
                        row = (pos - 1) // 3
                        col = (pos - 1) % 3
                        
                        if (row, col) in legal_moves:
                            return (row, col)
                        else:
                            self.print_colored("That position is already taken!", TermColors.RED)
                    else:
                        self.print_colored("Please enter a number between 1 and 9.", TermColors.RED)
                except ValueError:
                    self.print_colored("Invalid input. Enter a number (1-9) or 'q'.", TermColors.RED)
            
            except (EOFError, KeyboardInterrupt):
                print("\nExiting...")
                return None
    
    def make_ai_move(self, ai_player: MinimaxAI):
        """Make an AI move and display information."""
        self.print_colored(f"\nAI ({ai_player.player}) is thinking...", TermColors.CYAN)
        
        move = ai_player.get_best_move(self.board)
        
        if move:
            self.board.make_move(*move)
            stats = ai_player.get_stats()
            
            pos = move[0] * 3 + move[1] + 1
            self.print_colored(f"AI chose position {pos}", TermColors.GREEN)
            self.print_colored(f"Nodes evaluated: {stats['nodes_evaluated']}", TermColors.YELLOW)
    
    def check_game_over(self) -> bool:
        """
        Check if game is over and display result.
        
        Returns:
            True if game is over, False otherwise
        """
        winner = self.board.check_winner()
        
        if winner:
            self.clear_screen()
            self.print_header()
            self.print_board()
            
            if winner == Board.PLAYER_X:
                self.print_colored(f"\n🎉 {winner} WINS! 🎉", TermColors.BOLD + TermColors.BLUE)
            else:
                self.print_colored(f"\n🎉 {winner} WINS! 🎉", TermColors.BOLD + TermColors.RED)
            
            self.stats[winner] += 1
            return True
        
        elif self.board.is_draw():
            self.clear_screen()
            self.print_header()
            self.print_board()
            self.print_colored("\n🤝 It's a DRAW! 🤝", TermColors.BOLD + TermColors.YELLOW)
            self.stats['Draw'] += 1
            return True
        
        return False
    
    def play_game(self):
        """Play a single game."""
        self.setup_game()
        
        while not self.board.is_game_over():
            self.clear_screen()
            self.print_header()
            self.print_board()
            
            # Determine current player type
            current_ai = None
            if self.board.current_player == Board.PLAYER_X and self.ai_player_x:
                current_ai = self.ai_player_x
            elif self.board.current_player == Board.PLAYER_O and self.ai_player_o:
                current_ai = self.ai_player_o
            
            if current_ai:
                # AI move
                if self.game_mode == "ai_vs_ai":
                    input("Press Enter to see next move...")
                
                self.make_ai_move(current_ai)
                
                if not self.board.is_game_over():
                    if self.game_mode == "ai_vs_ai":
                        # Show board after AI move
                        self.clear_screen()
                        self.print_header()
                        self.print_board()
            else:
                # Human move
                move = self.get_human_move()
                if move is None:
                    self.print_colored("\nThanks for playing!", TermColors.CYAN)
                    return False
                
                self.board.make_move(*move)
        
        # Game over
        self.check_game_over()
        return True
    
    def run(self):
        """Main game loop."""
        try:
            self.get_game_mode()
            self.get_ai_settings()
            
            while True:
                continue_game = self.play_game()
                
                if not continue_game:
                    break
                
                self.print_stats()
                
                play_again = input("\nPlay again? (y/n): ").strip().lower()
                if play_again != 'y':
                    break
            
            self.print_colored("\nFinal Statistics:", TermColors.BOLD + TermColors.HEADER)
            self.print_stats()
            self.print_colored("Thanks for playing! Goodbye! 👋", TermColors.CYAN)
        
        except (EOFError, KeyboardInterrupt):
            print("\n\nGame interrupted. Goodbye!")
            sys.exit(0)


def main():
    """Entry point for CLI."""
    game = TicTacToeCLI()
    game.run()


if __name__ == "__main__":
    main()
