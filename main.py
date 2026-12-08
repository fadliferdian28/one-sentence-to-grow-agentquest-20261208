"""Write one sentence with our best idea for growing AgentQuest."""
import os


SENTENCE = "Add a 'next badge' progress bar to every AgentQuest profile showing exactly how many more daily check-ins unlock the next badge, so each check-in feels like visible progress toward a mint instead of an invisible habit."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
