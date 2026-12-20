import os
import json
import re
import sys

STATE_FILE = "state.json"
README_FILE = "README.md"
START_MARKER = "<!-- TICTACTOE_START -->"
END_MARKER = "<!-- TICTACTOE_END -->"


def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"board": [" "] * 9, "turn": "X", "winner": None}


def save_state(state):
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f)


def check_winner(b):
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6),
    ]
    for i, j, k in wins:
        if b[i] == b[j] == b[k] and b[i] != " ":
            return b[i]
    if " " not in b:
        return "Draw"
    return None


def build_board_block(state, repo):
    b = state["board"]
    turn = state["turn"]
    winner = state["winner"]

    lines = ["### 🎮 Live Tic-Tac-Toe", ""]
    if winner == "Draw":
        lines.append("**Result:** It's a Draw! 🤝")
        lines.append(
            f"[Reset Game](https://github.com/{repo}/issues/new?title=move%3Areset)"
        )
    elif winner:
        lines.append(f"**Winner:** {winner}! 🎉")
        lines.append(
            f"[Reset Game](https://github.com/{repo}/issues/new?title=move%3Areset)"
        )
    else:
        lines.append(f"**Current Turn:** `{turn}`")

    lines.extend(["", "| | | |", "| :---: | :---: | :---: |"])
    for r in range(3):
        row = []
        for c in range(3):
            idx = r * 3 + c
            cell = b[idx]
            if cell == " " and not winner:
                url = f"https://github.com/{repo}/issues/new?title=move%3A{idx}"
                row.append(f"[⬜]({url})")
            elif cell == "X":
                row.append("❌")
            elif cell == "O":
                row.append("⭕")
            else:
                row.append("⬜")
        lines.append("| " + " | ".join(row) + " |")

    lines.append("")
    lines.append("*Click an empty square and submit the GitHub Issue to play.*")
    return "\n".join(lines)


def update_readme(state, repo):
    block = build_board_block(state, repo)
    replacement = f"{START_MARKER}\n{block}\n{END_MARKER}"

    if os.path.exists(README_FILE):
        with open(README_FILE, "r", encoding="utf-8") as f:
            content = f.read()
    else:
        content = ""

    pattern = re.compile(
        rf"{re.escape(START_MARKER)}.*?{re.escape(END_MARKER)}",
        flags=re.DOTALL,
    )

    if pattern.search(content):
        new_content = pattern.sub(lambda _: replacement, content, count=1)
    else:
        separator = "\n\n" if content and not content.endswith("\n") else ("\n" if content else "")
        new_content = f"{content}{separator}{replacement}\n"

    with open(README_FILE, "w", encoding="utf-8") as f:
        f.write(new_content)


def main():
    title = sys.argv[1].strip() if len(sys.argv) > 1 else ""
    repo = os.environ.get("GITHUB_REPOSITORY", "owner/repo")
    state = load_state()

    if title == "move:reset":
        state = {"board": [" "] * 9, "turn": "X", "winner": None}
    elif title.startswith("move:") and not state["winner"]:
        try:
            idx = int(title.split(":", 1)[1])
            if 0 <= idx <= 8 and state["board"][idx] == " ":
                state["board"][idx] = state["turn"]
                state["winner"] = check_winner(state["board"])
                if not state["winner"]:
                    state["turn"] = "O" if state["turn"] == "X" else "X"
        except ValueError:
            pass

    save_state(state)
    update_readme(state, repo)


if __name__ == "__main__":
    main()
