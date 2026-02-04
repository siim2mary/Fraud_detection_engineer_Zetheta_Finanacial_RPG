import json # Used to save certificates as portable data files
from datetime import datetime # Stamps the certification with a completion date

class CertificationSystem:
    """Manages the issuance of digital badges and financial diplomas."""
    
    def __init__(self, player):
        self.player = player # Link to the player's level and rank data
        self.achievements = [] # List to store earned badges during the session

    def check_eligibility(self):
        """Evaluates player stats to see if they qualify for a new badge."""
        # Mastery Badge: Earned for reaching Level 5
        if self.player.level >= 5 and "Budgeting Pro" not in self.achievements:
            self._award_badge("Budgeting Pro", "Demonstrated consistent cash flow management.")
        
        # Debt-Free Badge: Earned for clearing all liabilities
        if self.player.debt <= 0 and self.player.level > 2 and "Debt Destroyer" not in self.achievements:
            self._award_badge("Debt Destroyer", "Successfully eliminated all high-interest debt.")

    def _award_badge(self, title, description):
        """Internal method to add badges and notify the player."""
        badge = {"title": title, "description": description, "date": str(datetime.now())}
        self.achievements.append(title) # Add to player's permanent record
        print(f"🏅 NEW ACHIEVEMENT: {title}!")
        print(f"   -> {description}")

    def generate_final_certificate(self):
        """Creates a JSON 'Diploma' verifying the player's job readiness."""
        if self.player.level < 10:
            return "❌ Level 10 required for Graduate Certification."

        # Structured data for the Zetheta valuation report
        certificate_data = {
            "candidate_name": self.player.name,
            "final_rank": self.player.rank,
            "net_worth": self.player.gp - self.player.debt,
            "achievements": self.achievements,
            "issue_date": str(datetime.now()),
            "verification_status": "ZETHTETA_VERIFIED"
        }

        # Export to a file for external proof
        filename = f"{self.player.name}_cert.json"
        with open(filename, "w") as f:
            json.dump(certificate_data, f, indent=4)
        
        return f"🎓 Certificate Generated: {filename}"

# --- Testing the Certification Logic ---
# --- Testing the Certification Logic with Dynamic Name ---
if __name__ == "__main__":
    from character_system import PlayerCharacter
    
    # NEW: Capture the name dynamically from the terminal
    p_name = input("Enter your character name for certification: ") 
    user = PlayerCharacter(p_name, "The Saver")
    
    # Setup the player to meet Zetheta requirements
    user.level = 10 
    user.debt = 0 
    user.gp = 15000 
    user.rank = "Financial Master"
    
    cert_engine = CertificationSystem(user)
    
    # 1. Run eligibility check (Awards badges based on name)
    cert_engine.check_eligibility()
    
    # 2. Generate the final verifiable document
    # This will now create a file named '(p_name)_cert.json'
    print(cert_engine.generate_final_certificate())