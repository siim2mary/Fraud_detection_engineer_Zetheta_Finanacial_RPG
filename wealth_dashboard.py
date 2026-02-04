# Part 7: Progress Tracking Dashboard
import os # Used to clear the terminal for a clean UI feel

class WealthDashboard:
    """The central hub for visualizing player growth and financial metrics."""
    
    def __init__(self, player, cert_system):
        self.player = player # Reference to the character's stats
        self.cert_system = cert_system # Reference to achievements and badges

    def _calculate_net_worth(self):
        """Calculates total value (Assets - Liabilities)."""
        return self.player.gp - self.player.debt

    def render_ui(self):
        """Generates a text-based visual dashboard for the terminal."""
        # Clear screen for a professional "App" experience
        os.system('cls' if os.name == 'nt' else 'clear') 
        
        net_worth = self._calculate_net_worth() # Get current financial value
        
        print("="*50)
        print(f"💰 FINANCIAL PROGRESS DASHBOARD | User: {self.player.name}")
        print("="*50)
        
        # Section 1: Core Stats
        print(f"Current Rank:  {self.player.rank} (Level {self.player.level})")
        print(f"Net Worth:     ${net_worth}")
        print(f"Liquid Cash:   ${self.player.gp}")
        print(f"Total Debt:    ${self.player.debt}")
        
        # Section 2: Visual Progress Bar for XP
        progress = int((self.player.xp / self.player.xp_to_next_level) * 20)
        bar = "█" * progress + "-" * (20 - progress)
        print(f"XP Progress:   [{bar}] {self.player.xp}/{self.player.xp_to_next_level}")
        
        # Section 3: Achievement Gallery
        print("-" * 50)
        print("🏆 EARNED BADGES:")
        if not self.cert_system.achievements:
            print("  > No badges earned yet. Complete quests to unlock!")
        for badge in self.cert_system.achievements:
            print(f"  [Verified] {badge}")
            
        # Section 4: Market Sentiment (from Adaptive Engine)
        status = "Healthy" if net_worth > 0 else "Critical"
        print("-" * 50)
        print(f"Financial Health Status: {status}")
        print("="*50)
        print("\nPress Enter to return to the Quest Menu...")
        input()

# --- Full Integration Test (Final Deployment) ---
# --- Full Integration Test with Dynamic Name ---
if __name__ == "__main__":
    from character_system import PlayerCharacter
    from certification_system import CertificationSystem
    
    # NEW: Capture the name dynamically
    p_name = input("Enter your character name: ") 
    user = PlayerCharacter(p_name, "The Investor")
    
    # 1. Simulate Progress for the User
    user.level = 4 
    user.gp = 8500
    user.debt = 2000
    user.xp = 145 
    
    # 2. Setup the Certification System
    certs = CertificationSystem(user)
    certs.check_eligibility() 
    
    # 3. Deploy the Dashboard (Will show p_name in the header)
    dashboard = WealthDashboard(user, certs)
    dashboard.render_ui()