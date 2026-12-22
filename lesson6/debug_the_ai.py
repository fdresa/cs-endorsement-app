# Course 4, Lesson 6: Debug the AI
# The request was: "Print each choice with its count and its percent of all answers."
# An assistant could return the code below. It runs, and one line is wrong.

results = [
    {"label": "a game", "count": 3},
    {"label": "a quiz", "count": 2},
    {"label": "a story", "count": 0},
    {"label": "a class poll", "count": 0},
]

total = 0
for result in results:
    total = total + result["count"]

print("Answers:", total)
for result in results:
    percent = round(result["count"] / len(results) * 100)
    print(result["label"], result["count"], str(percent) + "%")
