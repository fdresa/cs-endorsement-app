# CS Endorsement: Survey App

The Course 3 survey as a web application. You make your own copy of this repository, connect it to your Supabase project, and put it on the web with Vercel.

## What is in the folder

| File or folder | What it is |
| :---- | :---- |
| `app.py` | The program. It answers each address the browser asks for. |
| `templates/` | The pages people see. |
| `sql/new_question.sql` | Adds a new question, opens it, and closes it. |
| `sql/start_over.sql` | Builds the four survey tables. Only for a project where the Course 3 tables are missing. |
| `requirements.txt` | The Python libraries the app needs: `flask` and `requests`. |
| `lesson3/`, `lesson6/` | Practice files for those two lessons. |

## The two secrets

The app reads `SUPABASE_URL` and `SUPABASE_KEY` from its environment. They are set in two places: Codespaces secrets on GitHub, and Environment Variables on Vercel. Neither value belongs in a file in this repository.

## Run it in a codespace

```
python -m flask run --debug
```

Open the address Codespaces offers. Press Ctrl+C in the terminal to stop the app.

## What the survey stores

One question, one choice, and one grade level for each answer. The app has no accounts and does not ask for a name. Results stay hidden until 5 people have answered.

## Public means public

Anyone can read a public repository. Never put a key, a password, or student information in it.

## Course 4 portfolio

Fill in this section in Lesson 7.

* What this app does:
* Its public address:
* My Course 2 repository:
* My Course 3 repository:
