import re
import string
print("Welcome to your personal password checker")

password = input("\n Enter password to check: ")

score = 0
feedback = []

if len(password) >= 8:
	score += 2
else:
	feedback.append("Password incomplet, should be at least 8 characters.")
	
if re.search(r"[A-Z]", password):
	score += 2
else:
	feedback.append("Add at least an uppercase letters.")
if re.search(r"[a-z]", password):
	score += 2
else:
	feedback.append("Add at least an lowercase letters.")
if re.search(r"[0-9]", password):
	score += 2
else:
	feedback.append("Add numbers.")
if re.search(rf"[{re.escape(string.punctuation)}]", password):
	score += 2
else:
	feedback.append("Add at least a special characters.")


weak_passwords = [
    "password",
    "password123",
    "123456",
    "12345678",
    "qwerty",
    "admin",
    "letmein",
    "welcome",
    "iloveyou",
    "abc123"
]

normalized = password.lower()

normalized = normalized.replace("@", "a")
normalized = normalized.replace("0", "o")
normalized = normalized.replace("1", "i")
normalized = normalized.replace("$", "s")
normalized = normalized.replace("3", "e")
for weak in weak_passwords:

	if weak in normalized:
		score -= 4
		
		feedback.append(" password contains common patterns, change it to something better.")
		
		break
if re.search(r"(.)\1{2,}", password):

	score -= 2
	
	feedback.append("Avoid repeated characters.")

score = max(score, 0)	


if score <= 3:
	strength = "WEAK"
	
elif score <= 7:
	strength = "STRONG"

else:
	strength = "STRONG"	
	
print(f"password strength: {strength}")
print(f"Security score: {score}/10")

if feedback:
	
	print("\n Reccomendations: ")
	
	for item in feedback:
		print(f"- {item}")
else:
	print("\n Excellent password security.")
	

	
	
