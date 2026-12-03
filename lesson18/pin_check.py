# Class 18: a PIN check that allows 3 attempts, with while, break and continue.
CORRECT_PIN = "4321"
attempts = 0

while attempts < 3:
    pin = input("Enter your 4-digit PIN: ").strip()
    if not (pin.isdigit() and len(pin) == 4):
        print("A PIN has exactly 4 digits. Try again.")
        continue
    attempts += 1
    if pin == CORRECT_PIN:
        print("PIN correct. Welcome!")
        break
    print(f"Wrong PIN. {3 - attempts} attempt(s) left.")
else:
    print("Card blocked. Please contact the bank.")
