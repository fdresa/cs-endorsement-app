# Student A: Reading Log
#
# My notes:
# I tested it with 30, 30, 30, 30, 30 and it said I met the goal.
# Nothing went wrong.
# I did not use a loop because copying the line was faster.

day1 = int(input("Minutes on day 1: "))
day2 = int(input("Minutes on day 2: "))
day3 = int(input("Minutes on day 3: "))
day4 = int(input("Minutes on day 4: "))
day5 = int(input("Minutes on day 5: "))

total = day1 + day2 + day3 + day4 + day5
average = total / 5

print("Total:", total)
print("Average:", average)
if total > 100:
    print("You met the goal!")
else:
    print("Keep reading.")
