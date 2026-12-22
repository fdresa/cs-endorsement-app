-- Course 4, Lesson 1: a new question for the survey app
-- Run one part at a time in Supabase's SQL Editor, in the order the lab gives.
-- Lines marked CHANGE need your own values before you run them.
-- These parts use the four tables you built in Course 3. If your Course 3
-- tables are missing, run sql/start_over.sql once before Part 1.

-- Part 1: add your new question, then look up its id
-- CHANGE the question. Leave out apostrophes.
insert into public.survey_questions (question)
values ('Which project would you most like to build in class?');

select id, question from public.survey_questions order by id;

-- Part 2: add its choices
-- CHANGE every 2 to your new question's id, and change the labels.
insert into public.choices (question_id, label, sort_order) values
(2, 'a game', 1), (2, 'a quiz', 2), (2, 'a story', 3), (2, 'a class poll', 4);

-- Part 3: open the survey for this question only
-- CHANGE the 2 in the last line to your new question's id.
-- The first statement removes the Course 3 rule, which allowed every question.
drop policy if exists "anyone can add a survey response" on public.survey_responses;

grant insert on table public.survey_responses to anon;

create policy "anyone can answer the web survey"
on public.survey_responses
for insert to anon with check (question_id = 2);

-- Close it: run these two statements when you have finished collecting.
-- Run Part 3 again to reopen it.
revoke insert on table public.survey_responses from anon;

drop policy "anyone can answer the web survey" on public.survey_responses;
