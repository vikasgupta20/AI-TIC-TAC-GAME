"""
Demo script for Tic-Tac-Toe AI.

This script demonstrates the AI playing against itself and provides
performance statistics.
"""

from game.board import Board
from ai.minimax import MinimaxAI
import time


def demo_ai_vs_ai(num_games: int = 10, use_alpha_beta: bool = True):
    """
    Run AI vs AI demo games.
    
    Args:
        num_games: Number of games to play
        use_alpha_beta: Whether to use Alpha-Beta pruning
    """
    print("\n" + "=" * 60)
    print(f"    AI vs AI Demo - {num_games} Games")
    print(f"    Algorithm: {'Minimax with Alpha-Beta' if use_alpha_beta else 'Standard Minimax'}")
    print("=" * 60 + "\n")
    
    results = {'X': 0, 'O': 0, 'Draw': 0}
    total_nodes = 0
    total_time = 0
    
    for game_num in range(1, num_games + 1):
        print(f"Game {game_num}/{num_games}...", end=' ')
        
        board = Board()
        ai_x = MinimaxAI(Board.PLAYER_X, use_alpha_beta)
        ai_o = MinimaxAI(Board.PLAYER_O, use_alpha_beta)
        
        game_nodes = 0
        start_time = time.time()
        
        while not board.is_game_over():
            if board.current_player == Board.PLAYER_X:
                move = ai_x.get_best_move(board)
                game_nodes += ai_x.nodes_evaluated
            else:
                move = ai_o.get_best_move(board)
                game_nodes += ai_o.nodes_evaluated
            
            board.make_move(*move)
        
        game_time = time.time() - start_time
        
        winner = board.check_winner()
        if winner:
            results[winner] += 1
            print(f"{winner} wins! ", end='')
        else:
            results['Draw'] += 1
            print("Draw! ", end='')
        
        print(f"({game_nodes} nodes, {game_time:.3f}s)")
        
        total_nodes += game_nodes
        total_time += game_time
    
    # Print statistics
    print("\n" + "-" * 60)
    print("Results:")
    print(f"  X Wins:  {results['X']}")
    print(f"  O Wins:  {results['O']}")
    print(f"  Draws:   {results['Draw']}")
    print(f"\nPerformance:")
    print(f"  Total nodes evaluated: {total_nodes:,}")
    print(f"  Average nodes/game:    {total_nodes//num_games:,}")
    print(f"  Total time:            {total_time:.3f}s")
    print(f"  Average time/game:     {total_time/num_games:.3f}s")
    print("-" * 60 + "\n")


def demo_alpha_beta_comparison():
    """Compare standard Minimax vs Alpha-Beta pruning."""
    print("\n" + "=" * 60)
    print("    Alpha-Beta Pruning Performance Comparison")
    print("=" * 60 + "\n")
    
    board = Board()
    board.make_move(1, 1)  # X takes center
    board.make_move(0, 0)  # O takes corner
    
    # Standard Minimax
    print("Standard Minimax:")
    ai_standard = MinimaxAI(Board.PLAYER_X, use_alpha_beta=False)
    start = time.time()
    move_standard = ai_standard.get_best_move(board)
    time_standard = time.time() - start
    nodes_standard = ai_standard.nodes_evaluated
    
    print(f"  Best move: {move_standard}")
    print(f"  Nodes evaluated: {nodes_standard:,}")
    print(f"  Time: {time_standard:.4f}s")
    
    # Alpha-Beta
    print("\nMinimax with Alpha-Beta Pruning:")
    board.undo_move()
    board.undo_move()
    board.make_move(1, 1)
    board.make_move(0, 0)
    
    ai_alpha_beta = MinimaxAI(Board.PLAYER_X, use_alpha_beta=True)
    start = time.time()
    move_alpha_beta = ai_alpha_beta.get_best_move(board)
    time_alpha_beta = time.time() - start
    nodes_alpha_beta = ai_alpha_beta.nodes_evaluated
    
    print(f"  Best move: {move_alpha_beta}")
    print(f"  Nodes evaluated: {nodes_alpha_beta:,}")
    print(f"  Time: {time_alpha_beta:.4f}s")
    
    # Comparison
    node_reduction = (nodes_standard - nodes_alpha_beta) / nodes_standard * 100
    time_improvement = (time_standard - time_alpha_beta) / time_standard * 100
    
    print("\n" + "-" * 60)
    print("Improvement with Alpha-Beta:")
    print(f"  Nodes reduced:  {node_reduction:.1f}%")
    print(f"  Time saved:     {time_improvement:.1f}%")
    print(f"  Same result:    {move_standard == move_alpha_beta}")
    print("-" * 60 + "\n")


def demo_game_visualization():
    """Show a visual demo of one AI vs AI game."""
    print("\n" + "=" * 60)
    print("    Visual Demo - AI vs AI Game")
    print("=" * 60 + "\n")
    
    board = Board()
    ai_x = MinimaxAI(Board.PLAYER_X, use_alpha_beta=True)
    ai_o = MinimaxAI(Board.PLAYER_O, use_alpha_beta=True)
    
    move_num = 1
    
    while not board.is_game_over():
        print(f"Move {move_num}:")
        print(board)
        print()
        
        if board.current_player == Board.PLAYER_X:
            print(f"{board.current_player}'s turn (AI thinking...)")
            move = ai_x.get_best_move(board)
            stats = ai_x.get_stats()
        else:
            print(f"{board.current_player}'s turn (AI thinking...)")
            move = ai_o.get_best_move(board)
            stats = ai_o.get_stats()
        
        print(f"AI chose position: Row {move[0]}, Col {move[1]}")
        print(f"Nodes evaluated: {stats['nodes_evaluated']}")
        print("-" * 40 + "\n")
        
        board.make_move(*move)
        move_num += 1
        
        time.sleep(0.5)  # Pause for readability
    
    # Final board
    print("Final Board:")
    print(board)
    print()
    
    winner = board.check_winner()
    if winner:
        print(f"🎉 {winner} wins! 🎉")
    else:
        print("🤝 It's a draw! 🤝")
    
    print()


def main():
    """Run all demos."""
    print("\n" + "=" * 60)
    print("       TIC-TAC-TOE AI DEMONSTRATION")
    print("=" * 60)
    
    # Visual demo
    demo_game_visualization()
    
    input("Press Enter to continue to performance comparison...")
    
    # Alpha-Beta comparison
    demo_alpha_beta_comparison()
    
    input("Press Enter to run 50 AI vs AI games...")
    
    # Multiple games
    demo_ai_vs_ai(num_games=50, use_alpha_beta=True)
    
    print("\n✅ Demo complete!")
    print("\nTo play the game yourself, run:")
    print("  python -m ui.gui    (for graphical interface)")
    print("  python -m ui.cli    (for command-line interface)")
    print()


if __name__ == "__main__":
    main()
