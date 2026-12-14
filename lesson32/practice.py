"""Class 32 hands-on: Files, Part 1: reading and writing text files
Try each task yourself, then check practice_answers.py."""

# ---- Your turn 1 ----
# Your turn 1: write two lines into me.txt:
# your name and your city. Then print "saved".

# ---- Your turn 2 ----
# Your turn 2: predict the output, then run it.
with open("t.txt", "w", encoding="utf-8") as f:
    f.write("a\nb\n")
with open("t.txt", "a", encoding="utf-8") as f:
    f.write("c\n")
with open("t.txt", encoding="utf-8") as f:
    lines = f.read().splitlines()
print(len(lines), lines[-1])

# ---- Your turn 3 ----
# Your turn 3: use print(..., file=f) to write
# "Shop: Ravi Stores" and "Total: 750" into bill.txt.
# Then read the file back and print it.

# ---- Your turn 4 ----
# Your turn 4: save ["milk", "bread", "eggs"] to shop.txt,
# one per line. Read it back and print: 3 items: [...]

# ---- Your turn 5 ----
# Your turn 5: items = 4, total = 1060.
# Write "items=4" and "total=1060" into stats.txt with f-strings.
# Then read it back and print it.

# ---- Your turn 6 ----
# Your turn 6: write "Python files are easy to learn" to words.txt.
# Read it back and print the number of words.

# ---- Your turn 7 ----
# Your turn 7: write app_log.txt with three lines:
# "start", "error: price missing", "done".
# Read it and print only lines containing "error", with line numbers.

# ---- Your turn 8 ----
# Your turn 8: try to read settings.txt.
# If it is missing, print a message and use gst = 18.
# Print the gst rate at the end.

# ---- Your turn 9 ----
# Your turn 9: open me.txt (from Your turn 1) with mode "x".
# Catch FileExistsError and print "me.txt exists, kept it".

# ---- Your turn 10 ----
# Your turn 10: with pathlib, check if shop.txt exists.
# If it does, print its first line. If not, print "no file".

# ---- Your turn 11 ----
# Your turn 11: write "Dal: ₹90" into dal.txt with utf-8,
# then read it back and print it.

# ---- Homework ----
# 1. Write 3 tasks to todo.txt, one per line
# 2. Append a 4th task with mode "a"
# 3. Read it; print a numbered list with enumerate()
# 4. Handle FileNotFoundError; commit and push
