import streamlit as st
import json
from datetime import datetime
from character_system import PlayerCharacter
from certification_system import CertificationSystem

# 1. Page Configuration
st.set_page_config(page_title="Zetheta RPG", layout="wide")
st.title("🛡️ Zetheta: The Unified Financial RPG")

# 2. Session State Initialization
if 'player' not in st.session_state:
    st.session_state.player = None
    st.session_state.active_quest = None

# 3. Sidebar: Character Setup
with st.sidebar:
    st.header("👤 Profile Setup")
    p_name = st.text_input("Character Name:", placeholder="Enter name...")
    if st.button("Initialize RPG Systems"):
        if p_name:
            user = PlayerCharacter(p_name, "The Investor")
            st.session_state.player = user
            st.session_state.certs = CertificationSystem(user)
            st.success(f"System Online: {p_name}")
        else:
            st.error("Name is required!")

# 4. Main Gameplay Loop
if st.session_state.player:
    user = st.session_state.player
    certs = st.session_state.certs

    # --- DASHBOARD (Live Stats) ---
    st.divider()
    col_dash, col_act = st.columns([1, 1.2])

    with col_dash:
        st.subheader("📊 Live Financial Stats")
        net_worth = user.gp - user.debt
        st.metric("Net Worth", f"${net_worth}", delta=f"${user.gp} Cash")
        
        # XP Progress Bar
        xp_progress = min(user.xp / user.xp_to_next_level, 1.0)
        st.progress(xp_progress, text=f"Level {user.level} | XP: {int(user.xp)}/{int(user.xp_to_next_level)}")
        
        if user.debt > 0:
            st.error(f"⚠️ Debt: ${user.debt}")
            if st.button("💸 Pay Off $500 Debt"):
                if user.gp >= 500:
                    user.gp -= 500
                    user.debt -= 500
                    st.rerun()
        else:
            st.success("🎉 Status: Debt Free!")

    # --- ACTION HUB (High-Speed Gameplay) ---
    with col_act:
        st.subheader("🎯 Active Scenarios")
        
        # BOOSTED WORK ACTION
        st.write("### 💼 Career")
        if st.button("Work High-Skill Shift (+ $1000 GP, +150 XP)"):
            user.gp += 1000
            user.gain_xp(150) # 6x Faster than before
            st.toast("Big Salary Received!")
            st.rerun()

        st.divider()

        # BOOSTED QUESTS
        st.write("### 🚨 Quests")
        if st.session_state.active_quest is None:
            if st.button("Start Financial Quest"):
                st.session_state.active_quest = "Emergency"
                st.rerun()
        
        if st.session_state.active_quest == "Emergency":
            st.info("🚨 QUEST: The Broken Boiler! Repair cost: $1,200.")
            q1, q2 = st.columns(2)
            if q1.button("Pay Cash (-$1200, +300 XP)"):
                if user.gp >= 1200:
                    user.gp -= 1200
                    user.gain_xp(300) # Significant Level Jump
                    st.session_state.active_quest = None
                    st.rerun()
                else:
                    st.error("Not enough cash!")
            if q2.button("Use Credit (+$1200 Debt, +10 XP)"):
                user.debt += 1200
                user.gain_xp(10)
                st.session_state.active_quest = None
                st.rerun()

    # --- GRADUATION (The Goal) ---
    st.divider()
    st.subheader("🎓 Graduation & Certification")
    
    # Check if we meet Level 10
    if user.level >= 10:
        st.success("✅ You have reached Level 10! You are eligible for graduation.")
        if st.button("🎓 Generate Official Certificate"):
            certs.check_eligibility()
            result = certs.generate_final_certificate()
            st.balloons()
            
            cert_data = {
                "user": user.name, 
                "rank": user.rank, 
                "final_net_worth": net_worth,
                "badges": ["Master Saver", "Debt Crusher"],
                "date": str(datetime.now().date())
            }
            st.download_button("📥 Download JSON Diploma", json.dumps(cert_data, indent=4), f"{user.name}_diploma.json")
    else:
        st.warning(f"❌ Level 10 required for Graduation. You are currently Level {user.level}.")

else:
    st.info("Enter your name in the sidebar to start.")