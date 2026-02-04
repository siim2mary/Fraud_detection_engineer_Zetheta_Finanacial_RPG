import time # Used to simulate time-based pressure in budgeting
import random # Used to generate market volatility in investing

class FinancialMiniGames:
    """Contains logic for tactical budgeting and investing simulations."""
    
    def __init__(self, player):
        self.player = player # Link the game to the character progression system

    def budgeting_tetris(self):
        """Mini-game: Fit essential expenses into a fixed income block."""
        print("\n--- 🧩 MINI-GAME: Budgeting Tetris ---")
        income = 3000 # The total 'block' size available
        expenses = {
            "Rent": 1200, "Food": 400, "Utilities": 200, 
            "Streaming": 50, "Gym": 50, "Savings": 500
        }
        current_total = 0 # Track how many blocks are filled
        
        print(f"Total Monthly Income: ${income}")
        print("Select items to 'fit' into your budget without overflowing!")

        for item, cost in expenses.items():
            # Simulate real-time decision making pressure
            choice = input(f"Add {item} (${cost})? (y/n): ").lower()
            if choice == 'y':
                if current_total + cost <= income:
                    current_total += cost # Successful placement of expense
                    print(f"✅ {item} added. Remaining: ${income - current_total}")
                else:
                    # Penalty for overflowing the budget block
                    print(f"❌ ERROR: Budget Overflow! You cannot afford {item}.")
                    self.player.gain_xp(-10) # Deduct XP for poor budgeting
        
        # Reward for a balanced budget
        if current_total <= income and current_total > 2000:
            print("🏆 Budget Balanced! You earned a 'Frugal' buff.")
            self.player.gain_xp(100) # Significant XP for mastery

    def investment_runner(self):
        """Mini-game: Navigate a 'market run' to grow assets."""
        print("\n--- 🏃 MINI-GAME: Investment Runner ---")
        print("The market is moving fast! Decide when to 'Exit' your position.")
        
        current_multiplier = 1.0 # Starting market state
        active = True
        
        while active:
            # Simulate market ticks
            time.sleep(1) 
            growth = random.uniform(-0.1, 0.2) # Random market fluctuations
            current_multiplier += growth
            print(f"Current Portfolio Value: {current_multiplier:.2f}x")
            
            # Risk/Reward choice for the player
            action = input("Type 'EXIT' to take profits or 'HOLD' to continue: ").upper()
            
            if action == 'EXIT':
                profit = (current_multiplier - 1.0) * 500 # Calculate gains
                self.player.gp += int(profit) # Update player's gold
                self.player.gain_xp(50) # Reward for successful exit
                print(f"💰 Exited with ${int(profit)} profit!")
                active = False
            elif current_multiplier <= 0.5:
                # Market crash logic
                print("📉 MARKET CRASH! You stayed in too long and lost 50% of your bet.")
                self.player.gp -= 250 # Financial penalty
                active = False

# --- Testing the Mini-Games ---
# --- Testing the Mini-Games with Dynamic Name ---
if __name__ == "__main__":
    from character_system import PlayerCharacter
    
    # NEW: Capture the name dynamically
    p_name = input("Enter your character name: ") 
    user = PlayerCharacter(p_name, "The Investor")
    
    games = FinancialMiniGames(user)
    
    # Run the simulations
    games.budgeting_tetris() 
    games.investment_runner() 
    
    # Show updated financial stats after mini-games
    user.display_profile()