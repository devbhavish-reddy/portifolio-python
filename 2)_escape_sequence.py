# ESCAPE SEQUENCE IN PYTHON
# ---------- GROUP 1 : MOST USED ----------

print("1. Newline")                # \n          → Moves to the next line
print("Hello\nWorld")
print()

print("2. Horizontal Tab")         # \t          → Adds a tab space
print("Hello\tWorld")
print()

print("3. Backslash")              # \\          → Prints a single backslash
print("Hello\\World")
print()

print("4. Single Quote")           # \'          → Prints a single quote
print('it\'s Python')
print()

print("5. Double Quote")           # \"          → Prints a double quote
print("She said \"Hi\"")
print()


# ---------- GROUP 2 : CURSOR MOVEMENT ----------

print("6. Carriage Return")        # \r          → Moves cursor to start of line
print("Hello\rWorld")
print()

print("7. Backspace")              # \b          → Deletes the previous character
print("Helloo\b!")
print()

print("8. Form Feed")              # \f          → Moves to next page
print("Hello\fWorld")
print()

print("9. Vertical Tab")           # \v          → Adds vertical space
print("Hello\vWorld")
print()


# ---------- GROUP 3 : SPECIAL / INVISIBLE ----------

print("10. Null Character")        # \0          → Invisible empty character
print("Hello\0World")
print()

print("11. Bell Alert")            # \a          → Makes a beep sound
print("Hello\aWorld")
print()

print("12. Line Continuation")     # \newline    → Continues on next line, ignored in output
print("Hello \
World")
print()


# ---------- GROUP 4 : CODE BASED ----------

print("13. Hex Value")             # \xhh        → Prints character from hex code
print("\x48\x65\x6C\x6C\x6F")
print()

print("14. Octal Value")           # \ooo        → Prints character from octal code
print("\110\145\154\154\157")
print()


# ---------- GROUP 5 : UNICODE ----------

print("15. Unicode 16-bit")        # \uXXXX      → Prints symbol using 4-digit code
print("\u2764 \u2605 \u20B9")
print()

print("16. Unicode 32-bit")        # \UXXXXXXXX  → Prints emoji using 8-digit code
print("\U0001F600 \U0001F40D \U0001F525")
print()


# ================================================