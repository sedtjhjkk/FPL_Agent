import requests

def fetch_user_team(state):
    team_id = state.get("team_id", 8020418)  # user input
    gw = state.get("gw", 31)

    url = f"https://fantasy.premierleague.com/api/entry/{team_id}/event/{gw}/picks/"
    
    res = requests.get(url).json()

    state["user_picks_raw"] = res

    return state


# 👇 Test locally
if __name__ == "__main__":
    state = {
        "team_id": 8020418,   # replace with real FPL team ID
        "gw": 31              # gameweek
    }

    result = fetch_user_team(state)

    print("Response keys:", result["user_picks_raw"].keys())
    print("First pick:", result["user_picks_raw"]["picks"])