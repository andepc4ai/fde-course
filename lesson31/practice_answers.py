"""Class 31 hands-on answers. Each block was run on its own; its real output is in the comment above it.
Run one block at a time (some answers stop with an error on purpose)."""

# ---- Your turn 1 ----
# Output:
#   ValueError: price cannot be negative: -50
price = -50
if price < 0:
    raise ValueError(f"price cannot be negative: {price}")
print("price ok")

# ---- Your turn 2 ----
# Output:
#   ok 3
#   bad: negative
#   ok 5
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
# Output:
#   180.0
#   Not applied: price must be positive, got 0
def discount(price):
    if price <= 0:
        raise ValueError(f"price must be positive, got {price}")
    return price * 0.9

try:
    print(discount(200))
    print(discount(0))
except ValueError as e:
    print("Not applied:", e)

# ---- Your turn 4 ----
# Output:
#   caught: zero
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
# Output:
#   ok 25
#   TypeError -> age must be an int, got str
#   ValueError -> age cannot be negative: -2
def check_age(age):
    if not isinstance(age, int):
        raise TypeError(f"age must be an int, got {type(age).__name__}")
    if age < 0:
        raise ValueError(f"age cannot be negative: {age}")
    return age

for a in [25, "25", -2]:
    try:
        print("ok", check_age(a))
    except (TypeError, ValueError) as e:
        print(type(e).__name__, "->", e)

# ---- Your turn 6 ----
# Output:
#   Skipped: SMS is not built yet
def send_sms(phone):
    raise NotImplementedError("SMS is not built yet")

try:
    send_sms("9876543210")
except NotImplementedError as e:
    print("Skipped:", e)

# ---- Your turn 7 ----
# Output:
#   300
#   Declined: need 450, have 300
class LowBalanceError(Exception):
    pass

def withdraw(balance, amount):
    if amount > balance:
        raise LowBalanceError(f"need {amount}, have {balance}")
    return balance - amount

try:
    print(withdraw(500, 200))
    print(withdraw(300, 450))
except LowBalanceError as e:
    print("Declined:", e)

# ---- Your turn 8 ----
# Output:
#   EmptyNameError -> customer name is empty
class EmptyNameError(ValueError):
    pass

def check_name(name):
    if name.strip() == "":
        raise EmptyNameError("customer name is empty")
    return name

try:
    check_name("   ")
except ValueError as e:
    print(type(e).__name__, "->", e)

# ---- Your turn 9 ----
# Output:
#   CardDeclinedError -> card 4417 declined
#   UPITimeoutError -> UPI took too long
class PaymentError(Exception):
    pass
class CardDeclinedError(PaymentError):
    pass
class UPITimeoutError(PaymentError):
    pass

for err in [CardDeclinedError("card 4417 declined"), UPITimeoutError("UPI took too long")]:
    try:
        raise err
    except PaymentError as e:
        print(type(e).__name__, "->", e)

# ---- Your turn 10 ----
# Output:
#   oil: price cannot be negative, got -150
item, price = "oil", -150
try:
    if price < 0:
        raise ValueError(f"{item}: price cannot be negative, got {price}")
except ValueError as e:
    print(e)

# ---- Your turn 11 ----
# Output:
#   logging the bad weight
#   ValueError: could not convert string to float: '9.5kg'
try:
    float("9.5kg")
except ValueError:
    print("logging the bad weight")
    raise

# ---- Your turn 12 ----
# Output:
#   price 12.5
#   'twelve' is not a price | cause: could not convert string to float: 'twelve'
class PriceFormatError(Exception):
    pass

def read_price(text):
    try:
        return float(text)
    except ValueError as e:
        raise PriceFormatError(f"'{text}' is not a price") from e

for t in ["12.5", "twelve"]:
    try:
        print("price", read_price(t))
    except PriceFormatError as e:
        print(e, "| cause:", e.__cause__)

# ---- Your turn 13 ----
# Output:
#   2 problems
#    - no @ in kiran.shop.in
#    - no @ in sunil.gmail.com
def check_email(e):
    if "@" not in e:
        raise ValueError(f"no @ in {e}")

emails = ["ravi@shop.in", "kiran.shop.in", "anil@mail.com", "sunil.gmail.com"]
problems = []
for e in emails:
    try:
        check_email(e)
    except ValueError as err:
        problems.append(str(err))
print(len(problems), "problems")
for p in problems:
    print(" -", p)

# ---- Your turn 14 ----
# Output:
#   AssertionError: discount must be 0 to 50, got 60
discount = 60
assert 0 <= discount <= 50, f"discount must be 0 to 50, got {discount}"
print("discount ok")
