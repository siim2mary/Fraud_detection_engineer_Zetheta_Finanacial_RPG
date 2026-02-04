import random # Used to generate variable market conditions

class AdaptiveDifficulty:
    """Adjusts game difficulty based on player level and success rate."""
    
    def __init__(self, player):
        # Link the engine to the existing player object from Part 2
        self.player = player 
        # Base multiplier for financial volatility
        self.difficulty_spike = 1.0 

    def update_difficulty(self):
        """Scales economic challenge based on current Level and Rank."""
        # Every level increases the price of goods and market risk
        self.difficulty_spike = 1.0 + (self.player.level * 0.1) 
        print(f"⚙️ Adaptive Engine: Difficulty now at {self.difficulty_spike:.1f}x")

    def get_inflation_adjusted_cost(self, base_cost):
        """Calculates costs for Part 3/4 based on level-based inflation."""
        # Multiplies costs so higher-level players must manage larger budgets
        return int(base_cost * self.difficulty_spike)

    def trigger_market_event(self):
        """Generates dynamic 'Life Events' based on player performance."""
        # High-level players face more complex global events
        events = ["Minor Inflation", "Market Correction", "Economic Boom", "Black Swan Event"]
        
        # If player is 'Wealth Strategist', introduce more volatile events
        if self.player.level >= 5:
            event = random.choice(events) # Randomize based on current pool
        else:
            event = "Minor Inflation" # Tutorial-style events for low levels
            
        return self._process_event_impact(event)

    def _process_event_impact(self, event):
        """Calculates the specific stat penalty or bonus for the event."""
        print(f"🌍 GLOBAL EVENT: {event}")
        
        if event == "Black Swan Event":
            # High-level penalty: unexpected loss of 20% of GP
            loss = int(self.player.gp * 0.20)
            self.player.gp -= loss
            return f"Severe impact! Lost ${loss} from net worth."
            
        elif event == "Economic Boom":
            # Positive reinforcement for successful progress
            bonus = int(500 * self.difficulty_spike)
            self.player.gp += bonus
            return f"Market is up! Gained ${bonus} stimulus."
            
        return "Stable market conditions."

# --- Testing the Adaptive System ---
if __name__ == "__main__":
    from character_system import PlayerCharacter
    
    # Initialize a high-level player to see adaptive scaling
    user = PlayerCharacter("Joby", "The Investor")
    user.level = 6 # Manually setting level for test
    
    # Initialize Adaptive Engine
    ai_logic = AdaptiveDifficulty(user)
    
    # 1. Update difficulty based on player's new level
    ai_logic.update_difficulty()
    
    # 2. Show inflation impact
    old_price = 1000
    new_price = ai_logic.get_inflation_adjusted_cost(old_price)
    print(f"Base Cost: ${old_price} -> Inflation Adjusted: ${new_price}")
    
    # 3. Trigger a high-level market event
    print(ai_logic.trigger_market_event())