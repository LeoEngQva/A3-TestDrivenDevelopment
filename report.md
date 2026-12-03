# My view on clean code: *a title of your own*

<!--
The template for your report in Assignment 3: copy it to report.md in the root of your repo and write there, never
in this file. Keep the headings. Replace each comment with your text.

You write the report as you go: most exercises end with a step "Your findings on ..." that tells you which chapter
to add a few lines to. Bullets are fine while you work; rewrite them into prose before you hand in.

Every claim about your own work needs evidence that only you have: a commit (its SHA, linked), a line of code, a
number you measured, a mistake you made. A general definition without an example of your own does not count.

doc/writing-the-report.md explains what each part should contain, and how it is graded.
-->

- **Name:** *Leo Engkvist Qvarnström*
- **Email:** *leo.engkvist_qvarnstrom0016@stud.hkr.se*
- **Education program:** *Datasystemutvecklingsprogrammet*
- **Group in Assignment 2:** *the group, and a link to its repo*
- **Video:** *link to your video, 5 to 7 minutes*

## 1 What I think clean code is, version 1
My initial thoughts about clean code are the obvoius answer, that clean code is easier to maintain. But thinking further i also think that clean code makes code easier to read and understand aswell as eliminating the usage of duplicates.

<!--
Replace this comment with one to three paragraphs: what makes code easy or hard to read, test and change, in your
own words, from the code you have met so far.

Written at the end of exercise 03, before the course has said much about clean code, and committed then. Do not
change the text afterwards: chapter 11 compares with it, and the commit shows when it was written.
-->

## 2 The project and its tools
* uv - New to me but interesting and i look forward to learn more about this packet- and project handler
* poe - New to me but i like the way it makes things easier for tests
* ruff - New to me but they way it can help format and check the code quality is interesting
* Markdown - I have worked with markdown a little bit in a previous course but I do like the concept and is eager to become better writing in markdown


<!--
How a Python project is set up in the course, and the tools that keep it in order: uv, poe, ruff, pytest, coverage.
Which helped you, which got in your way, and which would you keep in your next project?
-->

### What I did

### An open question

### What I think now

## 3 Unit tests

<!-- Writing tests: what to test, arrange-act-assert, fixtures, parametrize, coverage and what it does not show. -->

### What I did
During Exercise 4, I learned a lot about how to structure unit tests and how to think when designing them. One important concept was the use of a fixture in the test file. By including the *fixture* as a parameter in a test, each test automatically receives a fresh instance of the game, which helps ensure that tests remain independent of one another.

I also learned the value of using a `FakeDie` class in tests. This allowed me to test scenarios where the game depends on a die roll while still having full control over the outcome. By replacing the real die with a fake implementation, I could create predictable test cases and verify that the game behaved correctly under specific conditions

parametrize I learned was a good way to comprimize many tests into one, for example in exercise 4 I first wrote 4 different tests testing a `ValueError`. With parametrize I could test all of the cases in one. At first I thought that it was easier to read and understand four different tests but after using parametrize and really looking into it I think i will try to use it as I belive it is good practice and easier to read.


### An open question

### What I think now

## 4 TDD

<!-- Test-driven development: red, green, refactor, and what it did to your code and the way you worked. -->

### What I did

### An open question

### What I think now

## 5 Code that is hard to test

<!--
Code that was not written to be tested: what made it hard (input, output, randomness, time, globals),
characterisation tests, seams, test doubles and monkeypatch.
-->

### What I did

### An open question

### What I think now

## 6 Clean code

<!-- Names, functions, structure, smells and refactorings: the code you made cleaner, and the rules you broke. -->

### What I did

### An open question

### What I think now

## 7 Metrics

<!-- The numbers from ruff, radon, complexipy and coverage: what they showed, and what they did not. -->

### What I did

### An open question

### What I think now

## 8 Teamwork in Assignment 2

<!--
What you saw of your own and your group's work: what was hard or a challenge, in the code and between you, and a
part of your own work you are pleased with. From your diary and the group's history.
-->

## 9 My own refactoring

<!--
A small refactoring of your own, in this repo: the code before, the tests you put around it first, the steps, and
the code after, measured before and after. Link the commits, and the tags before and after.
-->

## 10 The whole quiz

<!--
For grade 4 and 5: the rest of the quiz after chapter 9, under test and refactored, both bugs fixed test first,
measured before and after. If you aim for grade 3, write "Not done." here.
-->

## 11 What I think clean code is, version 2

<!--
Written last. What you think clean code is now, set next to version 1: what changed, what did not, and why. Point to
the chapters that changed your mind.
-->

## 12 References

<!-- The sources you refer to in the text: at least one from the course and one from outside it. -->
