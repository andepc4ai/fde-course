# Class 6: print a simple shop receipt.
# Lines that start with # are comments. Python ignores them.

print("Sri Sai Kirana Store")
print("Nizampet, Hyderabad")
print("-" * 30)

print("Rice 5 kg", "Rs 350")          # print can take many values
print("Oil 1 litre", "Rs 160", sep=" : ")   # sep: what goes between values
print("Sugar 1 kg", end=" ")          # end: what goes at the end of the line
print("Rs 48")

print("-" * 30)
print("Total: Rs", 350 + 160 + 48)
print("Thank you!\nVisit again.")   # \n starts a new line
