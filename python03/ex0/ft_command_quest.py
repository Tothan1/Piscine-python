import sys
print("=== Command Quest ===")
print(f"Program name: {sys.argv[0]}")
n = len(sys.argv)
if n - 1 != 0:
    print(f"Arguments received: {n - 1}")
else:
    print("No arguments provided!")

# Start from index 1 to skip the script name
for i in range(1, n):
    print(f"Argument {i}: {sys.argv[i]}")
print(f"Total arguments: {n}")
