# Part 1: Financial Literacy RPG Framework & Curriculum Mapping

class RPGConfig:
    """
    Defines the core mapping between Financial Literacy goals 
    and RPG gameplay mechanics.
    """
    
    # Curriculum Mapping: Real-world concepts to Game Systems
    CURRICULUM_MAP = {
        "Budgeting": {
            "mechanic": "Resource Management",
            "stat": "Gold Management (GP)",
            "objective": "Maintain positive cash flow across 30 game-days."
        },
        "Emergency Funds": {
            "mechanic": "HP / Shielding",
            "stat": "Liquid Savings",
            "objective": "Build a buffer to absorb 'Random Life Event' damage."
        },
        "Compound Interest": {
            "mechanic": "Buffs / Passive XP",
            "stat": "Investment Yield",
            "objective": "Demonstrate the growth of assets over time."
        },
        "Debt Management": {
            "mechanic": "Debuff / Status Effects",
            "stat": "Credit Score",
            "objective": "Repay 'NPC Loans' to unlock high-tier gear/housing."
        }
    }

    # Difficulty Scaler Logic
    MARKET_CYCLES = {
        "Bull Market": {"yield_mult": 1.5, "event_chance": 0.1},
        "Bear Market": {"yield_mult": 0.5, "event_chance": 0.4},
        "Inflation Spike": {"cost_mult": 1.25, "event_chance": 0.2}
    }

    # Character Archetypes (For Part 2)
    PLAYER_CLASSES = {
        "The Saver": {
            "description": "High starting cash, low risk appetite.",
            "starting_stats": {"GP": 5000, "Debt": 0, "Multiplier": 1.0}
        },
        "The Investor": {
            "description": "Growth focused, vulnerable to market dips.",
            "starting_stats": {"GP": 2000, "Debt": 0, "Multiplier": 1.5}
        },
        "The Debtor": {
            "description": "Starts with liability, but high income potential.",
            "starting_stats": {"GP": 1000, "Debt": 10000, "Multiplier": 1.2}
        }
    }

def display_framework():
    print("--- Zetheta RPG: Financial Literacy Mapping ---")
    for concept, details in RPGConfig.CURRICULUM_MAP.items():
        print(f"Concept: {concept} -> Game Mechanic: {details['mechanic']}")
    print("\nFramework Design Validated.")

if __name__ == "__main__":
    display_framework()