"""Entry for make.fun bounty: One Line From Your Suitcase After the Trip"""
import os

LINE = 'You packed for a beach holiday and came home with three snow globes, a wet swimsuit, and me still zipped shut by the door.'

def main():
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.path.dirname(__file__), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
