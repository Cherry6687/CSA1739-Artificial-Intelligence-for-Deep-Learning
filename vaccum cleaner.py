# Simple Vacuum Cleaner Problem

# Get input from user
left_room = input("Is Left Room dirty? (yes/no): ").lower()
right_room = input("Is Right Room dirty? (yes/no): ").lower()

# Vacuum starts at LEFT room
print("\nVacuum is in LEFT room.")

# Clean left room
if left_room == "yes":
    print("Cleaning LEFT room...")
else:
    print("LEFT room already clean.")

# Move to right room
print("Moving to RIGHT room...")

# Clean right room
if right_room == "yes":
    print("Cleaning RIGHT room...")
else:
    print("RIGHT room already clean.")

print("\nAll rooms are clean now!")
