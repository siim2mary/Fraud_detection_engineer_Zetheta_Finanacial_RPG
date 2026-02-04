import random  # Import random to simulate market and life uncertainty
from character_system import PlayerCharacter  # Import the character class from Part 2

class QuestEngine:
    """The 'Brain' of the RPG that manages branching financial scenarios."""
    
    def __init__(self, player):
        self.player = player  # Store the player object to modify stats based on choices

    def run_scenario(self, scenario_type):
        """Triggers a specific financial quest based on the input type."""
        if scenario_type == "Emergency":
            self._emergency_fund_quest()  # Launch the liquidity management scenario
        elif scenario_type == "Investment":
            self._market_opportunity_quest()  # Launch the risk/reward scenario

    def _emergency_fund_quest(self):
        """Scenario focusing on the importance of liquid savings."""
        print("\n--- 🚨 QUEST: The Broken Boiler ---")  # Present the narrative hook
        print("A winter storm hit! Your heating system is dead. Repair cost: $1,200.")  # Define the financial hit
        print("1. Pay from Savings (-$1,200, +50 XP)")  # Option 1: Good financial habit
        print("2. Use High-Interest Credit Card (+$1,200 Debt, -10 XP)")  # Option 2: Bad debt trap
        
        choice = input("Decision (1 or 2): ")  # Capture player input
        
        if choice == "1":
            self.player.gp -= 1200  # Deduct gold from player's balance
            self.player.gain_xp(50)  # Reward player with XP for wise saving
            print("✅ Smart move! Your 'Emergency Fund' protected your long-term growth.")
        else:
            self.player.debt += 1200  # Increase the debt counter on character sheet
            print("❌ Warning: Debt interest will now slow down your level progression.")

    def _market_opportunity_quest(self):
        """Scenario teaching market volatility and risk tolerance."""
        print("\n--- 📈 QUEST: The Crypto Surge ---")  # Present an investment scenario
        print("A new digital asset is trending. Do you invest your remaining GP?")  # Present the risk
        print("1. Invest 50% of your GP (High Risk/High Reward)")  # High risk tolerance option
        print("2. Stay diversified in Index Quests (Stable growth)")  # Low risk tolerance option
        
        choice = input("Decision (1 or 2): ")  # Capture player input
        
        outcome = random.choice(["Success", "Crash"])  # Use randomness for market cycles
        
        if choice == "1":
            amount = self.player.gp * 0.5  # Calculate 50% of current gold
            if outcome == "Success":
                self.player.gp += amount  # Double the investment on success
                self.player.gain_xp(100)  # Reward high-risk success with high XP
                print(f"🚀 Success! You gained ${amount}. Your Net Worth is soaring!")
            else:
                self.player.gp -= amount  # Lose the investment on crash
                print(f"📉 Crash! You lost ${amount}. Volatility is a harsh teacher.")
        else:
            self.player.gain_xp(30)  # Smaller, safer XP reward for diversification
            print("🛡️ Wise diversification. You avoided the risk and earned steady XP.")

# --- Simulation Runner for Zetheta Part 3 ---
# --- Simulation Runner for Zetheta Part 3 with Dynamic Name ---
if __name__ == "__main__":
    # 1. Capture name dynamically
    p_name = input("Enter your character name: ")
    
    # 2. Initialize character from Part 2 with the dynamic name
    user = PlayerCharacter(p_name, "The Saver") 
    
    # 3. Initialize quest engine with the character
    engine = QuestEngine(user) 
    
    # 4. Display starting stats (Shows PNAME)
    user.display_profile() 
    
    # 5. Run the scenarios
    engine.run_scenario("Emergency")
    engine.run_scenario("Investment")
    
    # 6. Display final results after choices
    user.display_profile()