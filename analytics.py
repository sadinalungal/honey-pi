from collections import Counter
def run_report():
    try:
        with open("attacks.log", "r") as f:
            pwds = [line.split("Pass: ")[1].strip() for line in f if "Pass: " in line]
        print("\n--- TOP 5 ATTACK PASSWORDS ---")
        for p, c in Counter(pwds).most_common(5):
            print(f"{p}: {c} attempts")
    except:
        print("No log file found yet.")
if __name__ == "__main__":
    run_report()