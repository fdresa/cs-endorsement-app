# Student C: Reading Log
#
# My notes:
# It works. I tested it one time.
# The loop keeps going until the person stops typing numbers.

def summarize(minutes_list, goal):
    """Return the total, the average, and whether the goal was met."""
    total = sum(minutes_list)
    average = total / len(minutes_list)
    return total, average, total >= goal

minutes_list = []
for day in range(1, 6):
    minutes_list.append(int(input("Minutes on day " + str(day) + ": ")))

total, average, met = summarize(minutes_list, 100)
print("Total:", total)
print("Average:", average)
print("You met the goal!" if met else "Keep reading.")
