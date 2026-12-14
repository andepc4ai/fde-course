"""Class 31 hands-on: Raising errors and custom exceptions.
Try each task yourself, then check practice_answers.py."""

# ---- Your turn 1 ----
# Your turn 1: price = -50.
# If price is below 0, raise ValueError with a clear message.

# ---- Your turn 2 ----
# Your turn 2: predict the three lines, then run it.
def check(q):
    if q < 0:
        raise ValueError("negative")
    print("ok", q)

for q in [3, -1, 5]:
    try:
        check(q)
    except ValueError as e:
        print("bad:", e)

# ---- Your turn 3 ----
# Your turn 3: this function only prints a warning.
# Change it to raise ValueError, and catch it in the caller.
def discount(price):
    if price <= 0:
        print("bad price")
        return
    return price * 0.9

# ---- Your turn 4 ----
# Your turn 4: predict the output. Which prints run?
def step2(x):
    if x == 0:
        raise ValueError("zero")
    print("step2 done")

def step1(x):
    step2(x)
    print("step1 done")

try:
    step1(0)
except ValueError as e:
    print("caught:", e)

# ---- Your turn 5 ----
# Your turn 5: check_age(age) raises TypeError if age is not an int,
# and ValueError if age is below 0. Test 25, "25" and -2.

# ---- Your turn 6 ----
# Your turn 6: send_sms(phone) is not built yet.
# Make it raise NotImplementedError, call it, and print Skipped.

# ---- Your turn 7 ----
# Your turn 7: create LowBalanceError. withdraw(balance, amount) raises it
# when amount > balance, else returns the new balance.
# Try withdraw(500, 200) and withdraw(300, 450).

# ---- Your turn 8 ----
# Your turn 8: create EmptyNameError built on ValueError.
# Raise it for an empty name, and catch it with except ValueError.

# ---- Your turn 9 ----
# Your turn 9: make PaymentError, with two children:
# CardDeclinedError and UPITimeoutError.
# Raise each one and catch both with one except PaymentError.

# ---- Your turn 10 ----
# Your turn 10: improve this message so it says
# which item, which rule and the actual value.
raise ValueError("invalid")   # item = "oil", price = -150

# ---- Your turn 11 ----
# Your turn 11: predict what this prints, and whether it crashes.
try:
    float("9.5kg")
except ValueError:
    print("logging the bad weight")
    raise

# ---- Your turn 12 ----
# Your turn 12: create PriceFormatError. read_price(text) converts text
# to float; if that fails, raise PriceFormatError from the ValueError.
# Print the message and the cause for "12.5" and "twelve".

# ---- Your turn 13 ----
# Your turn 13: check each email. Raise ValueError if it has no @.
# Collect every problem in a list, then print them all.
emails = ["ravi@shop.in", "kiran.shop.in", "anil@mail.com", "sunil.gmail.com"]

# ---- Your turn 14 ----
# Your turn 14: discount = 60. Use assert to check that discount
# is between 0 and 50, with a clear message.
