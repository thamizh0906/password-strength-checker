password= input("Enter a password:")
print("you entered:",password)
length_ok = len(password) >= 8
has_upper = any(c.isupper() for c in password)
has_lower = any(c.islower() for c in password)
has_digit = any(c.isdigit() for c in password)
has_special = any(not c.isalnum() for c in password)
score = sum([length_ok, has_upper, has_lower, has_digit, has_special])

if score <= 2:
    strength = "Weak"
elif score <= 4:
    strength = "Medium"
else:
    strength = "Strong"

print("Strength:", strength)
if not length_ok:
    print("- Use at least 8 characters")
if not has_upper:
    print("- Add an uppercase letter")
if not has_lower:
    print("- Add a lowercase letter")
if not has_digit:
    print("- Add a number")
if not has_special:
    print("- Add a special character (@, #, $, !)")

