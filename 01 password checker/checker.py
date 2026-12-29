COMMON = {"password", "123456", "12345678", "qwerty", "admin",
          "welcome", "iloveyou", "letmein", "india", "abc123"}

password = input("Enter a test password: ")

checks = {
    "At least 12 characters": len(password) >= 12,
    "Has an uppercase letter": any(c.isupper() for c in password),
    "Has a lowercase letter": any(c.islower() for c in password),
    "Has a number": any(c.isdigit() for c in password),
    "Has a symbol": any(not c.isalnum() for c in password),
}

for rule, passed in checks.items():
    print("PASS" if passed else "FAIL", "-", rule)

# Also catch things like Password@123
lower = password.lower()
base = lower.rstrip("0123456789!@#$%^&*._-")
swaps = str.maketrans("@0$13", "aosie")
is_common = any(w in COMMON or w.translate(swaps) in COMMON for w in (lower, base))

score = sum(checks.values())

if is_common:
    rating = "WEAK (based on a common password)"
elif score == 5:
    rating = "STRONG"
elif score >= 3:
    rating = "MEDIUM"
else:
    rating = "WEAK"

print(f"\nScore: {score}/5")
print("Rating:", rating)

missing = [rule for rule, passed in checks.items() if not passed]
if missing:
    print("To improve, fix these:", ", ".join(missing))
if is_common:
    print("Avoid common words with numbers or symbols added at the end.")