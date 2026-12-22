# Student B: Reading Log
#
# My notes:
# First my total was always the last day. I printed total inside the loop
# and saw it start over each time, so I moved total = 0 above the loop.
# I tested 20, 20, 20, 20, 20 because that is exactly 100.
# The loop runs 5 times. Each time it asks for a day and adds it to total.
# I ran out of time before I could check the average.

total = 0
for day in range(1, 6):
    minutes = int(input("Minutes on day " + str(day) + ": "))
    total = total + minutes

average = total / day + 1

print("Total:", total)
print("Average:", average)
if total >= 100:
    print("You met the goal!")
else:
    print("Keep reading.")
