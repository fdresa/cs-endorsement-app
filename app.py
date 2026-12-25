# Course 4: The survey app, on the web
# This is Course 3's survey_app.py with web pages in place of the menu.

import os
import requests
from flask import Flask, render_template, request

# Settings: Lab 1 has you change these three.
QUESTION_ID = 1
TITLE = "Class Survey"
COLOR = "#001344"

# Results stay hidden until this many people have answered (Course 3, Lesson 5).
SMALLEST_GROUP = 5

url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")
headers = {"apikey": key}

app = Flask(__name__)

def read_table(table, wanted):
    """Read rows from one table. Return a list of dictionaries, or an empty list if the request failed."""
    try:
        response = requests.get(url + "/rest/v1/" + table, headers=headers, params=wanted, timeout=10)
    except requests.RequestException:
        print("Could not reach the database to read", table)
        return []
    if response.status_code != 200:
        print("Could not read", table, "- status code", response.status_code)
        return []
    return response.json()

def save(grade, choice_id):
    """Add one response row. Return the status code, or 0 if the database could not be reached."""
    row = {"question_id": QUESTION_ID, "grade": grade, "choice_id": choice_id}
    try:
        response = requests.post(url + "/rest/v1/survey_responses", headers=headers, json=row, timeout=10)
    except requests.RequestException:
        return 0
    return response.status_code

def read_choices():
    """Return this question's choices, in menu order."""
    return read_table("choices", {"question_id": "eq." + str(QUESTION_ID), "order": "sort_order"})

def count_answers(choices, responses):
    """Return one dictionary for each choice, with its label and how many people picked it."""
    counts = {}
    for response in responses:
        counts[response["choice_id"]] = counts.get(response["choice_id"], 0) + 1
    results = []
    for choice in choices:
        results.append({"label": choice["label"], "count": counts.get(choice["id"], 0)})
    return results

def show(page, **values):
    """Fill in one of the pages in the templates folder and return it."""
    return render_template(page, title=TITLE, color=COLOR, **values)

@app.get("/")
def survey_page():
    """The front page: the question, its choices, and a grade menu."""
    if url is None or key is None:
        return show("message.html", message="The app cannot find SUPABASE_URL or SUPABASE_KEY.")
    questions = read_table("survey_questions", {"id": "eq." + str(QUESTION_ID)})
    choices = read_choices()
    grades = read_table("grades", {"order": "sort_order"})
    if len(questions) == 0 or len(choices) == 0:
        return show("message.html", message="The question could not be read. Check QUESTION_ID, and check that the Supabase project is not paused.")
    return show("survey.html", question=questions[0]["question"], choices=choices, grades=grades)

@app.post("/answer")
def answer_page():
    """Receive one answer from the form, save it, and say what happened."""
    grade = request.form.get("grade", "")
    picked = request.form.get("choice_id", "")
    choice_id = None
    for choice in read_choices():
        if str(choice["id"]) == picked:
            choice_id = choice["id"]
    if grade == "" or choice_id is None:
        return show("message.html", message="No answer was saved. Go back, pick an answer and a grade, and send it again.")
    code = save(grade, choice_id)
    if code == 201:
        return show("message.html", message="Your answer was saved. Thank you.")
    elif code == 401:
        return show("message.html", message="This survey is closed. No answer was saved.")
    else:
        print("Answer not saved. Status code:", code)
        return show("message.html", message="Your answer was not saved. Tell the person who runs this survey.")

@app.get("/results")
def results_page():
    """Count the answers for each choice and show them."""
    choices = read_choices()
    if len(choices) == 0:
        return show("message.html", message="The results could not be read. Check that the Supabase project is not paused.")
    responses = read_table("survey_responses", {"question_id": "eq." + str(QUESTION_ID)})
    total = len(responses)
    if total < SMALLEST_GROUP:
        return show("message.html", message="Results appear after " + str(SMALLEST_GROUP) + " answers.")
    return show("results.html", results=count_answers(choices, responses), total=total)
