import os
import json
import sys

STATE_FILE = "state.json"
README_FILE = "README.md"

def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r") as f:
            return json.load(f)
    return {"board": [" "] * 9, "turn": "X", "winner": None}

def save_state(state):
    with open(STATE_FILE, "w") as f:
        json.dump(state, f)

def check_winner(b):
    wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for i, j, k in wins:
        if b[i] == b[j] == b[k] and b[i] != " ":
            return b[i]
    if " " not in b:
        return "Draw"
    return None

def render_readme(state, repo):
    b = state["board"]
    turn = state["turn"]
    winner = state["winner"]

    md = "# 🎮 Live Tic-Tac-Toe\n\n"
    if winner == "Draw":
        md += "## Result: It's a Draw! 🤝\n"
        md += f"[Click here to Reset Game](https://github.com/{repo}/issues/new?title=move%3Areset)\n\n"
    elif winner:
        md += f"## Winner: {winner}! 🎉\n"
        md += f"[Click here to Reset Game](https://github.com/{repo}/issues/new?title=move%3Areset)\n\n"
    else:
        md += f"**Current Turn:** `{turn}`\n\n"

    md += "| | | |\n| :---: | :---: | :---: |\n"
    for r in range(3):
        row_str = "|"
        for c in range(3):
            idx = r * 3 + c
            cell = b[idx]
            if cell == " " and not winner:
                link = f"https://github.com/{repo}/issues/new?title=move%3A{idx}"
                row_str += f" [⬜]({link}) |"
            elif cell == "X":
                row_str += " ❌ |"
            elif cell == "O":
                row_str += " ⭕ |"
            else:
                row_str += " ⬜ |"
        md += row_str + "\n"

    md += "\n*Click an empty square and submit the GitHub Issue to make your move!*\n"
    with open(README_FILE, "w", encoding="utf-8") as f:
        f.write(md)

def main():
    title = sys.argv[1].strip()
    repo = os.environ.get("GITHUB_REPOSITORY", "owner/repo")
    state = load_state()

    if title == "move:reset":
        state = {"board": [" "] * 9, "turn": "X", "winner": None}
    elif title.startswith("move:") and not state["winner"]:
        try:
            idx = int(title.split(":")[1])
            if 0 <= idx <= 8 and state["board"][idx] == " ":
                state["board"][idx] = state["turn"]
                state["winner"] = check_winner(state["board"])
                if not state["winner"]:
                    state["turn"] = "O" if state["turn"] == "X" else "X"
        except ValueError:
            pass

    save_state(state)
    render_readme(state, repo)

if __name__ == "__main__":
    main()
