import sys
print("=== Player Score Analytics ===")
n = len(sys.argv)
score = []

for arg in sys.argv[1:]:
    try:
        score.append(int(arg))
    except ValueError:
        print(f"Invalid parameter: '{arg}'")


# Start from index 1 to skip the script name
if len(score) == 0:
    print(
        "No scores provided. Usage: python3 ft_score_analytics.py <score1>"
        "<score2> ...")
else:
    print(f"Scores processed: {score}")
    print(f"Total players: {len(score)}")
    print(f"Total score: {sum(score)}")
    print(f"Average score: {sum(score) / len(score)}")
    print(f"High score: {max(score)}")
    print(f"Low score: {min(score)}")
    print(f"Score score: {max(score) - min(score)}")

# finally:
