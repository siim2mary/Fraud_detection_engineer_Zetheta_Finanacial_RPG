import os
import sys

# --- THE POWER FIX ---
# This ensures we don't just append to a broken path, but explicitly point to the bin
target_bin = r'C:\Program Files\Graphviz\bin'

if os.path.exists(target_bin):
    os.environ["PATH"] = target_bin + os.pathsep + os.environ["PATH"]
else:
    print(f"CRITICAL ERROR: The folder {target_bin} was not found.")
    print("Please download and install Graphviz from https://graphviz.org/download/")
    sys.exit(1)

try:
    from diagrams import Diagram, Cluster, Edge
    from diagrams.programming.language import Python
    from diagrams.onprem.database import PostgreSQL
    from diagrams.generic.device import Tablet
    from diagrams.generic.network import Firewall
    from diagrams.onprem.client import User
except ImportError:
    print("Error: 'diagrams' module missing. Run: pip install diagrams")
    sys.exit(1)

with Diagram("Financial Literacy RPG Framework", show=False, direction="LR", filename="rpg_arch_map"):
    player = User("Learner/Player")

    with Cluster("Layer 1: Design & Ingestion"):
        curriculum = PostgreSQL("Financial Curriculum\n(Budgeting/Investment/Debt)")
        char_creator = Python("Character Creator\n(Financial Archetypes)")

    with Cluster("Layer 2: Quest Engine"):
        with Cluster("Processing Core"):
            quest_logic = Python("Branching Scenarios\n(Life Events)")
            adaptive_ai = Python("Difficulty Scaler\n(Market Cycles)")
        games = [Python("Budgeting Mini-Game"), Python("Portfolio Simulator")]

    with Cluster("Layer 3: Analytics & Certification"):
        portal = Tablet("Wealth Dashboard\n(Progress Tracking)")
        cert = Firewall("Certification System\n(Achievement Badges)")

    player >> char_creator >> curriculum >> quest_logic
    quest_logic >> [adaptive_ai, games[0], games[1]] >> portal
    portal >> Edge(label="Milestones Achieved") >> cert

print("Success! Check your folder for 'rpg_arch_map.png'.")