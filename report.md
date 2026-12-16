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
- **Group in Assignment 2:** *Group 5, [Group5 Repo](https://github.com/LeoEngQva/A2-yatzy-group-project)*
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

Parametrize I learned was a good way to comprimize many tests into one, for example in exercise 4 I first wrote 4 different tests testing a `ValueError`. With parametrize I could test all of the cases in one. At first I thought that it was easier to read and understand four different tests but after using parametrize and really looking into it I think i will try to use it as I belive it is good practice and easier

Within the last 3 steps of the exercise i got introduced to TDD with writing a test that failed because of a bug in the code. With the failed test i could easily find where the bug came from and fix it so the test went green instead. I wrote a test, which failed, and then fixed the bug by finding what was wrong in the code [3167097](https://github.com/LeoEngQva/A3-TestDrivenDevelopment/commit/3167097a0aeae47e3744fcc61d494a507e3706ce)

### An open question
The coverage did not find the bug because there were no test written for it.

What I found out about coverage is that 100% coverage tells me that every line of code and its possible paths has been checked, it does not tell me if I have not tested a specific edge case like the one I got to fix in the end of exercise 4. A low coverage is informative because it tells me which lines in the code that has not yet been tested so it gives me information about what to write the tests for. High coverage I believe is informative in the way that it tells me that all lines of code with its different paths has been taken but it does not tell me if there is a bug beacues of an error in logic in the code.

### What I think now
When writing unit tests I think that you need to have an understanding of what it is that needs to be tested, an understanding of the flow in the code and the rules of the code that is to be tested. I also think that making a list of the rules, then from those rules make a list of the cases that should and need to be tested with the help of the coverage report is a great way of keeping track of what has been done and needs to be done. Another thing I believe is important is to understand that eventhough there is 100% coverage of the code it can still contain bugs and therefore you will need to look over the tests and see that all edges of the rules has been gone through and tested.

## 4 TDD

<!-- Test-driven development: red, green, refactor, and what it did to your code and the way you worked. -->

### What I did
During exercise 5, I got to learn about the practice of TDD, where you write the tests first and expect them to be red/fail. Then, you write just enough code to make them green/pass. I also got into the habit of committing frequently, but only when the tests were either marked with ```xfail``` or when all tests passed without failures.

When writing the test and they got green/passed I like to let AI just double check what I have written, most of the time it just says good job and I move on but in this case it told me that I had a syntax error in an assertion. This made me dig deeper and ask what was wrong because I could not see it, what happend was I had forgotten the parentheses when doing a method call for ```is_over()``` in the assertion. [f584b5c](https://github.com/LeoEngQva/A3-TestDrivenDevelopment/commit/f584b5cbfc0a9ca6bbb9fe7ecab2e10afaf765c3) the test still passed since what it looked for was a ```True``` value, and because a method object is a truthy value the test didnt catch it as an assertion error. So I added the parentheses [df4c716](https://github.com/LeoEngQva/A3-TestDrivenDevelopment/commit/df4c716e078b1471cc4d1f34335aa1133dc894bb) but it made me think, eventhough a test is green, doesn't mean it is correct.

After running the tournament code, I could see that the strategy with a limit of 25 won the most games. However, the results were very evenly distributed, with both strategies winning around 500 games each, although the strategy with a limit of 25 won slightly more often.

### An open question
Writing tests first was an interesting way to work. I feel like if you want to work in a TDD environment, you need to have a clear understanding of the project and its rules. The biggest benefit of TDD, in my opinion, is that you write only the minimum amount of code needed to make a test pass. Then, with each new test, you expand the implementation to satisfy all the tests. This approach leads to simpler solutions, as I only focus on solving one problem at a time. It also became easier to debug since there were fewer changes to the code that I had to look through. Additionally, TDD encourages high test coverage because the implementation is developed alongside the tests.

An example of when the test decides the design was in test 4 where ```HoldAt()``` were required to work without an argument, so I had to introduce a default limit in the ```init()``` method as can be seen in the commit [9d16def](https://github.com/LeoEngQva/A3-TestDrivenDevelopment/commit/9d16def7c81a4164bc17ccbeb3bc3f4a66678295).

I would not say that there was a step that was too big that made me stay red for long but when implementing ```play_turn()``` I initially only need to check that the strategy rolled until it wanted to hold and hold when the strategy stopped rolling. Then, test 9 needed a new requirement, I needed to check if a 1 was rolled which should end the players turn. Since my implementation uses a loop it was not enough to just exit the loop because the function would still call ```game.hold()``` so i had to change the behaviour of the function so if a 1 was rolled it exited the function [bb8d77f](https://github.com/LeoEngQva/A3-TestDrivenDevelopment/commit/bb8d77fb4b33f4f532d4e273a93f9b10d0e549c8).

### What I think now
Initially, writing tests first felt strange since I had never done it before, but as I got further into the exercise, it became easier, and I started to really like the concept. I can see why a developer would choose TDD over writing code first, but I also think that to use TDD effectively, you need a clear understanding of the project's requirements and how the project is expected to behave.

Another thing I like about the TDD approach is that you only need to write enough code to satisfy the current test rather than trying to implement everything at once. This makes debugging easier because the changes are usually small, and if something doesn't work as expected, it is easier to identify the problem, undo the implementation, and try again.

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
