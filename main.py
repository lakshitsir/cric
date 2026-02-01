from fastapi import FastAPI
import random
import datetime

app = FastAPI(
    title="Lakshit's Cricket API",
    description="Advanced Cricket API with Live/Upcoming Logic by @lakshitpatidar",
    version="5.0"
)

# ==========================================
# ⚙️ MASTER SETTINGS (Yaha se control hoga)
# ==========================================
# Agar match chal raha hai to isko True karo, nahi to False.
IS_MATCH_LIVE = True 

# Developer Branding
DEV_TAG = "👨‍💻 Developer: @lakshitpatidar"

# ==========================================
# 🏏 LOGIC ENGINE
# ==========================================

@app.get("/")
def home():
    return {
        "status": "Online",
        "message": "Cricket API is running.",
        "maintainer": DEV_TAG
    }

@app.get("/match-details")
def get_match_details():
    """
    Smart Endpoint:
    - Automatically detects if match is LIVE or UPCOMING based on settings.
    - Returns detailed stats as requested.
    """
    
    # ---------------------------------------
    # SCENARIO 1: MATCH IS NOT LIVE (UPCOMING)
    # ---------------------------------------
    if not IS_MATCH_LIVE:
        # Agle match ki date calculate karte hain (e.g., day after tomorrow)
        next_date = (datetime.datetime.now() + datetime.timedelta(days=2)).strftime("%d %B %Y")
        
        return {
            "match_status": "UPCOMING",
            "message": "Abhi koi match live nahi hai.",
            "next_match_info": {
                "teams": "India vs Pakistan",
                "date": next_date,
                "time": "02:30 PM IST",
                "stadium": "Narendra Modi Stadium",
                "location": "Ahmedabad, Gujarat",
                "capacity": "132,000"
            },
            "developer_credit": DEV_TAG
        }

    # ---------------------------------------
    # SCENARIO 2: MATCH IS LIVE (FULL STATS)
    # ---------------------------------------
    else:
        # --- 1. Toss Logic ---
        teams = ["India", "Australia"]
        toss_winner = "India" # Fixed for demo, or use random.choice(teams)
        decision = "Batting"
        
        # --- 2. Score Simulation (Fake Data Generator) ---
        runs = random.randint(140, 200)
        wickets = random.randint(2, 6)
        overs = f"{random.randint(18, 35)}.{random.randint(0, 5)}"
        
        # --- 3. Batsman Stats (Calculation) ---
        batsman_name = "Rohit Sharma"
        b_runs = random.randint(45, 90)
        b_balls = random.randint(30, 60)
        # Strike Rate Formula: (Runs / Balls) * 100
        strike_rate = round((b_runs / b_balls) * 100, 2)
        
        # --- 4. Bowler Stats ---
        bowler_name = "Mitchell Starc"
        
        # --- 5. Final JSON Response ---
        return {
            "match_status": "LIVE",
            "header": {
                "match": f"{teams[0]} vs {teams[1]}",
                "type": "Final Match",
                "venue": "Wankhede Stadium, Mumbai"
            },
            "toss_report": {
                "winner": toss_winner,
                "selection": decision,
                "summary": f"🪙 {toss_winner} ne toss jeeta aur {decision} select kiya."
            },
            "live_score": {
                "batting_team": teams[0],
                "score": f"{runs}/{wickets}",
                "overs": overs,
                "current_run_rate": round(runs/float(overs), 2)
            },
            "current_players": {
                "batsman": {
                    "name": batsman_name,
                    "stats": f"{b_runs} runs in {b_balls} balls", # "Kitni balls me kitne run"
                    "strike_rate": strike_rate
                },
                "bowler": {
                    "name": bowler_name,
                    "spell": "3.2 Overs - 24 Runs - 1 Wicket"
                }
            },
            "developer_credit": DEV_TAG
        }
