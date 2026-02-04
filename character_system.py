import time
from rpg_framework import RPGConfig  # Importing the mapping from Part 1

class PlayerCharacter:
    def __init__(self, name, archetype_name):
        self.name = name
        self.archetype = RPGConfig.PLAYER_CLASSES.get(archetype_name)
        
        # Core Financial Stats
        self.gp = self.archetype['starting_stats']['GP']
        self.debt = self.archetype['starting_stats']['Debt']
        self.multiplier = self.archetype['starting_stats']['Multiplier']
        
        # Progression Stats
        self.level = 1
        self.xp = 0
        self.xp_to_next_level = 100
        self.rank = "Financial Novice"

    def gain_xp(self, amount):
        """Calculates XP gain and checks for Level Up milestones."""
        adjusted_xp = amount * self.multiplier
        self.xp += adjusted_xp
        print(f"📈 {self.name} gained {adjusted_xp} Financial XP!")
        
        if self.xp >= self.xp_to_next_level:
            self._level_up()

    def _level_up(self):
        """Triggers level progression and rank updates."""
        self.level += 1
        self.xp -= self.xp_to_next_level
        self.xp_to_next_level = int(self.xp_to_next_level * 1.5) # Dynamic difficulty
        
        # Update Rank based on Level
        if self.level == 3: self.rank = "Budgeting Apprentice"
        elif self.level == 7: self.rank = "Wealth Strategist"
        elif self.level == 10: self.rank = "Financial Master"
        
        print(f"🎉 LEVEL UP! You are now Level {self.level} [{self.rank}]")
        print(f"Next level requires {self.xp_to_next_level} XP.")

    def display_profile(self):
        """Displays the player's current financial standing."""
        print(f"\n{'='*30}")
        print(f"PLAYER: {self.name} | RANK: {self.rank}")
        print(f"LIQUID GP: ${self.gp} | DEBT: ${self.debt}")
        print(f"LEVEL: {self.level} | XP: {self.xp}/{self.xp_to_next_level}")
        print(f"{'='*30}\n")

# --- Character Creation Execution ---
if __name__ == "__main__":
    print("Welcome to Zetheta Financial RPG")
    p_name = input("Enter your character name: ")
    print("Choose Archetype: 1. The Saver | 2. The Investor | 3. The Debtor")
    
    choice = input("Choice: ")
    mapping = {"1": "The Saver", "2": "The Investor", "3": "The Debtor"}
    
    player = PlayerCharacter(p_name, mapping.get(choice, "The Saver"))
    player.display_profile()
    
    # Simulate first quest reward
    time.sleep(1)
    player.gain_xp(120) 
    #player.display_profile()