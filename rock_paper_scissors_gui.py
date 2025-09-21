"""
Rock Paper Scissors GUI Game using Tkinter
A graphical version of the classic Rock Paper Scissors game
"""
import tkinter as tk
from tkinter import messagebox
import random

class RockPaperScissorsGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock Paper Scissors")
        self.root.geometry("500x600")
        self.root.configure(bg="#f0f0f0")
        
        # Game state
        self.player_score = 0
        self.computer_score = 0
        self.ties = 0
        self.total_rounds = 0
        self.choices = ['rock', 'paper', 'scissors']
        
        # Create GUI elements
        self.create_widgets()
        
    def create_widgets(self):
        """Create and layout all GUI widgets for the game."""
        # Title
        title_label = tk.Label(
            self.root, 
            text="🎮 Rock Paper Scissors 🎮", 
            font=("Arial", 20, "bold"),
            bg="#f0f0f0",
            fg="#333"
        )
        title_label.pack(pady=20)
        
        # Detailed Scoreboard
        self.scoreboard_frame = tk.LabelFrame(
            self.root,
            text="📊 Detailed Scoreboard 📊",
            font=("Arial", 12, "bold"),
            bg="#f0f0f0",
            fg="#333",
            padx=10,
            pady=10
        )
        self.scoreboard_frame.pack(pady=10, padx=20, fill="x")
        
        # Create scoreboard grid
        scoreboard_grid = tk.Frame(self.scoreboard_frame, bg="#f0f0f0")
        scoreboard_grid.pack()
        
        # Headers
        tk.Label(scoreboard_grid, text="Category", font=("Arial", 11, "bold"), 
                bg="#f0f0f0", width=12).grid(row=0, column=0, padx=5, pady=2)
        tk.Label(scoreboard_grid, text="Count", font=("Arial", 11, "bold"), 
                bg="#f0f0f0", width=8).grid(row=0, column=1, padx=5, pady=2)
        tk.Label(scoreboard_grid, text="Percentage", font=("Arial", 11, "bold"), 
                bg="#f0f0f0", width=12).grid(row=0, column=2, padx=5, pady=2)
        
        # Player wins row
        tk.Label(scoreboard_grid, text="🏆 Player Wins", font=("Arial", 10), 
                bg="#e8f5e8", fg="#2e7d2e", width=12).grid(row=1, column=0, padx=5, pady=2, sticky="ew")
        self.player_wins_count = tk.Label(scoreboard_grid, text="0", font=("Arial", 10, "bold"), 
                                         bg="#e8f5e8", fg="#2e7d2e", width=8)
        self.player_wins_count.grid(row=1, column=1, padx=5, pady=2)
        self.player_wins_percent = tk.Label(scoreboard_grid, text="0%", font=("Arial", 10), 
                                           bg="#e8f5e8", fg="#2e7d2e", width=12)
        self.player_wins_percent.grid(row=1, column=2, padx=5, pady=2)
        
        # Computer wins row
        tk.Label(scoreboard_grid, text="🤖 Computer Wins", font=("Arial", 10), 
                bg="#ffe8e8", fg="#d32f2f", width=12).grid(row=2, column=0, padx=5, pady=2, sticky="ew")
        self.computer_wins_count = tk.Label(scoreboard_grid, text="0", font=("Arial", 10, "bold"), 
                                           bg="#ffe8e8", fg="#d32f2f", width=8)
        self.computer_wins_count.grid(row=2, column=1, padx=5, pady=2)
        self.computer_wins_percent = tk.Label(scoreboard_grid, text="0%", font=("Arial", 10), 
                                             bg="#ffe8e8", fg="#d32f2f", width=12)
        self.computer_wins_percent.grid(row=2, column=2, padx=5, pady=2)
        
        # Ties row
        tk.Label(scoreboard_grid, text="🤝 Ties", font=("Arial", 10), 
                bg="#fff8e1", fg="#f57c00", width=12).grid(row=3, column=0, padx=5, pady=2, sticky="ew")
        self.ties_count = tk.Label(scoreboard_grid, text="0", font=("Arial", 10, "bold"), 
                                  bg="#fff8e1", fg="#f57c00", width=8)
        self.ties_count.grid(row=3, column=1, padx=5, pady=2)
        self.ties_percent = tk.Label(scoreboard_grid, text="0%", font=("Arial", 10), 
                                    bg="#fff8e1", fg="#f57c00", width=12)
        self.ties_percent.grid(row=3, column=2, padx=5, pady=2)
        
        # Total rounds row
        tk.Label(scoreboard_grid, text="🎯 Total Rounds", font=("Arial", 10, "bold"), 
                bg="#e3f2fd", fg="#1976d2", width=12).grid(row=4, column=0, padx=5, pady=2, sticky="ew")
        self.total_rounds_count = tk.Label(scoreboard_grid, text="0", font=("Arial", 10, "bold"), 
                                          bg="#e3f2fd", fg="#1976d2", width=8)
        self.total_rounds_count.grid(row=4, column=1, padx=5, pady=2)
        tk.Label(scoreboard_grid, text="100%", font=("Arial", 10), 
                bg="#e3f2fd", fg="#1976d2", width=12).grid(row=4, column=2, padx=5, pady=2)
        
        # Simple score display (keeping the original for quick reference)
        self.score_frame = tk.Frame(self.root, bg="#f0f0f0")
        self.score_frame.pack(pady=5)
        
        self.score_label = tk.Label(
            self.score_frame,
            text=f"Quick Score - Player: {self.player_score}  |  Computer: {self.computer_score}",
            font=("Arial", 14, "bold"),
            bg="#f0f0f0",
            fg="#333"
        )
        self.score_label.pack()
        
        # Choice display area
        self.choice_frame = tk.Frame(self.root, bg="#f0f0f0")
        self.choice_frame.pack(pady=20)
        
        # Player choice display
        self.player_choice_label = tk.Label(
            self.choice_frame,
            text="Your choice:",
            font=("Arial", 12),
            bg="#f0f0f0"
        )
        self.player_choice_label.grid(row=0, column=0, padx=20)
        
        self.player_display = tk.Label(
            self.choice_frame,
            text="❓",
            font=("Arial", 48),
            bg="#e8e8e8",
            width=3,
            height=2,
            relief="raised"
        )
        self.player_display.grid(row=1, column=0, padx=20, pady=10)
        
        # VS label
        vs_label = tk.Label(
            self.choice_frame,
            text="VS",
            font=("Arial", 16, "bold"),
            bg="#f0f0f0",
            fg="#ff6b6b"
        )
        vs_label.grid(row=1, column=1, padx=10)
        
        # Computer choice display
        self.computer_choice_label = tk.Label(
            self.choice_frame,
            text="Computer choice:",
            font=("Arial", 12),
            bg="#f0f0f0"
        )
        self.computer_choice_label.grid(row=0, column=2, padx=20)
        
        self.computer_display = tk.Label(
            self.choice_frame,
            text="❓",
            font=("Arial", 48),
            bg="#e8e8e8",
            width=3,
            height=2,
            relief="raised"
        )
        self.computer_display.grid(row=1, column=2, padx=20, pady=10)
        
        # Button frame
        self.button_frame = tk.Frame(self.root, bg="#f0f0f0")
        self.button_frame.pack(pady=30)
        
        # Choice buttons
        self.rock_button = tk.Button(
            self.button_frame,
            text="🪨\nRock",
            font=("Arial", 14, "bold"),
            bg="#ff9999",
            fg="white",
            width=8,
            height=3,
            relief="raised",
            command=lambda: self.play_game('rock')
        )
        self.rock_button.grid(row=0, column=0, padx=10)
        
        self.paper_button = tk.Button(
            self.button_frame,
            text="📄\nPaper",
            font=("Arial", 14, "bold"),
            bg="#99ccff",
            fg="white",
            width=8,
            height=3,
            relief="raised",
            command=lambda: self.play_game('paper')
        )
        self.paper_button.grid(row=0, column=1, padx=10)
        
        self.scissors_button = tk.Button(
            self.button_frame,
            text="✂️\nScissors",
            font=("Arial", 14, "bold"),
            bg="#ffcc99",
            fg="white",
            width=8,
            height=3,
            relief="raised",
            command=lambda: self.play_game('scissors')
        )
        self.scissors_button.grid(row=0, column=2, padx=10)
        
        # Result display
        self.result_label = tk.Label(
            self.root,
            text="Choose your weapon!",
            font=("Arial", 16, "bold"),
            bg="#f0f0f0",
            fg="#333",
            height=2
        )
        self.result_label.pack(pady=20)
        
        # Control buttons
        self.control_frame = tk.Frame(self.root, bg="#f0f0f0")
        self.control_frame.pack(pady=20)
        
        self.reset_button = tk.Button(
            self.control_frame,
            text="Reset Score",
            font=("Arial", 12),
            bg="#ffd700",
            fg="black",
            width=12,
            command=self.reset_game
        )
        self.reset_button.grid(row=0, column=0, padx=10)
        
        self.quit_button = tk.Button(
            self.control_frame,
            text="Quit Game",
            font=("Arial", 12),
            bg="#ff6b6b",
            fg="white",
            width=12,
            command=self.quit_game
        )
        self.quit_button.grid(row=0, column=1, padx=10)
        
    def get_choice_emoji(self, choice):
        """Return emoji representation of choice"""
        emoji_map = {
            'rock': '🪨',
            'paper': '📄',
            'scissors': '✂️'
        }
        return emoji_map.get(choice, '❓')
    
    def update_detailed_scoreboard(self):
        """Update the detailed scoreboard with current statistics"""
        # Update counts
        self.player_wins_count.config(text=str(self.player_score))
        self.computer_wins_count.config(text=str(self.computer_score))
        self.ties_count.config(text=str(self.ties))
        self.total_rounds_count.config(text=str(self.total_rounds))
        
        # Calculate and update percentages
        if self.total_rounds > 0:
            player_percent = round((self.player_score / self.total_rounds) * 100, 1)
            computer_percent = round((self.computer_score / self.total_rounds) * 100, 1)
            ties_percent = round((self.ties / self.total_rounds) * 100, 1)
            
            self.player_wins_percent.config(text=f"{player_percent}%")
            self.computer_wins_percent.config(text=f"{computer_percent}%")
            self.ties_percent.config(text=f"{ties_percent}%")
        else:
            self.player_wins_percent.config(text="0%")
            self.computer_wins_percent.config(text="0%")
            self.ties_percent.config(text="0%")
    
    def get_winner(self, player, computer):
        """Determine the winner of the round"""
        if player == computer:
            return 'tie'
        elif (player == 'rock' and computer == 'scissors') or \
             (player == 'paper' and computer == 'rock') or \
             (player == 'scissors' and computer == 'paper'):
            return 'player'
        else:
            return 'computer'
    
    def play_game(self, player_choice):
        """Play a round of the game"""
        # Get computer choice
        computer_choice = random.choice(self.choices)
        
        # Update displays
        self.player_display.config(text=self.get_choice_emoji(player_choice))
        self.computer_display.config(text=self.get_choice_emoji(computer_choice))
        
        # Determine winner
        winner = self.get_winner(player_choice, computer_choice)
        
        # Update scores and display result
        self.total_rounds += 1
        
        if winner == 'player':
            self.player_score += 1
            result_text = "🎉 You Win! 🎉"
            result_color = "#4CAF50"
        elif winner == 'computer':
            self.computer_score += 1
            result_text = "💻 Computer Wins! 💻"
            result_color = "#FF5722"
        else:
            self.ties += 1
            result_text = "🤝 It's a Tie! 🤝"
            result_color = "#FFC107"
        
        # Update result display
        self.result_label.config(text=result_text, fg=result_color)
        
        # Update score displays
        self.score_label.config(
            text=f"Quick Score - Player: {self.player_score}  |  Computer: {self.computer_score}"
        )
        
        # Update detailed scoreboard
        self.update_detailed_scoreboard()
        
        # Add some visual feedback to buttons
        self.flash_buttons()
    
    def flash_buttons(self):
        """Add visual feedback by briefly changing button colors"""
        # Disable buttons temporarily
        self.rock_button.config(state="disabled")
        self.paper_button.config(state="disabled")
        self.scissors_button.config(state="disabled")
        
        # Re-enable after a short delay
        self.root.after(1000, self.enable_buttons)
    
    def enable_buttons(self):
        """Re-enable choice buttons"""
        self.rock_button.config(state="normal")
        self.paper_button.config(state="normal")
        self.scissors_button.config(state="normal")
    
    def reset_game(self):
        """Reset the game scores"""
        result = messagebox.askyesno("Reset Game", "Are you sure you want to reset the scores?")
        if result:
            self.player_score = 0
            self.computer_score = 0
            self.ties = 0
            self.total_rounds = 0
            self.score_label.config(
                text=f"Quick Score - Player: {self.player_score}  |  Computer: {self.computer_score}"
            )
            self.result_label.config(text="Choose your weapon!", fg="#333")
            self.player_display.config(text="❓")
            self.computer_display.config(text="❓")
            self.update_detailed_scoreboard()
    
    def quit_game(self):
        """Quit the game with confirmation"""
        result = messagebox.askyesno("Quit Game", "Are you sure you want to quit?")
        if result:
            self.root.quit()

def main():
    """Main function to run the GUI game"""
    root = tk.Tk()
    game = RockPaperScissorsGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
