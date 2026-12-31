# HYROX Weekly Running Tracker

weekly_goal = 10
total_miles = 0

print("Welcome to the HYROX Running Tracker!")

for day in range(1, 8):
    miles = float(input(f"Day {day} - Miles ran: "))
    total_miles += miles

print(f"Total miles: {total_miles:.2f}")

if total_miles >= weekly_goal:
    print("Congratulations! You reached your goal!")
else:
    remaining = weekly_goal - total_miles
    print(f"You were {remaining:.2f} miles short.")
    
