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


## 2 The project and its tools
<!--
How a Python project is set up in the course, and the tools that keep it in order: uv, poe, ruff, pytest, coverage.
Which helped you, which got in your way, and which would you keep in your next project?
-->

### What I did
So far in this project (having completed 6 exercises at the time of writing), I've gotten to familiarize myself with the tools provided by Mikael. Before this project, most of these tools were new to me, but they have made working with the exercises easier and faster.

uv - Using uv has really been a treat since it's super fast and combines package management and virtual environments into one tool. I like how easy it has made managing dependencies without having to set everything up manually myself.

poe - Having poe also speeds things up since, with the way this project is set up, the command uv run poe check runs three different checks at once instead of me having to remember three different commands every time.

ruff - I really like Ruff in this project because it helps enforce a maximum line length of 100 characters, making the code easier to read. I also like how it helps with formatting, such as managing whitespace and ensuring there is enough space between different parts of the code.

pytest - I really like pytest because it makes writing and running tests easier. I especially like how it helps me check that my code works as expected without having to test everything manually. I also like how pytest allows me to use ```@pytest.mark.parametrize``` to test multiple inputs with a single test function.

coverage - I like how coverage shows which parts of my code have been tested and which parts I've missed. It helps me see where I might need to add more tests. One thing to consider with coverage is that even though having 100% coverage sounds great, it does not mean the code is bug-free. It only means that all lines have been executed by tests, not necessarily that everything works correctly.

markdown - I have used Markdown in a previous project and was already familiar with it, though I had never written a report in Markdown before. So far, I prefer writing in Markdown over writing in something like a Word document.

### An open question
I would say that all of the tools help me in one way or another, but before they helped me, they did get in my way a little. This was mostly because I was unfamiliar with the tools and did not know how to use and apply them in my workflow.

### What I think now
I would probably keep all of these tools in future projects, as they really made my life easier when working with the exercises and the group project.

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
Exercise 6 got me into testing code that is not written for tests, code that mixes randomness with input and output as well as keeping state in globals. I began with making pytest fixtures such as monkeypatch and capsys so that I could write characterisation tests to see what the game does as it is right now, bugs and all. A characterisation test is written to fail at first, I let pytest tell me what it does, so when the test is run I get an output that is used to make the test pass. One issue with these characterisation tests is that they are brittle, meaning if I change one letter in an output many of the tests will fail again.

I then started moving decisions out of the loops inside the functions into their own functions that returns a ```True``` or ```False``` value based on the arguments passed to them. This made it so I could write unit tests so I could test functions on their own because all the function does is get a value in and return a value out. [9d33f4e](https://github.com/LeoEngQva/A3-TestDrivenDevelopment/commit/9d33f4e7e5105bf8031f695cf199787205b5f3f5)

After that I started changing the functions so that they no longer depended directly on things like ```random.randint```, ```input``` and ```print```. Instead I passed these into the functions as parameters with their original functions as default values. This meant that the game would still work normally, but when testing I could replace them with stand-ins. I also removed the global scores dictionary and instead passed the current score into each turn function and returned the updated score. This made the functions more independent and easier to test. 

Finally I wrote unit tests using stand-ins for the dice and input. By using a list with append I could also collect the output from the game without using capsys. This made the tests more focused because I could control exactly what happened during each turn. I also tested an entire game where either the human or computer wins. The biggest thing I learned from this exercise was how making small changes to the structure of the code can make it much easier to test without changing how the program behaves.
[6f290aa](https://github.com/LeoEngQva/A3-TestDrivenDevelopment/commit/6f290aa1e27a3904b1a59b51d48e288072d142e9) and [c68652e](https://github.com/LeoEngQva/A3-TestDrivenDevelopment/commit/c68652e8f1f16a48ab76b77e14f3fa9db523affb)

### An open question
The code was hard to test because all the logic was mixed, the code originally interacted with the outside world through keyboard inputs, printed output, and randomness. I think the hardest part to get around was the global variable ```scores```, which was a dictionary that both human and computer turns relied on. The dictionary made it harder to test the functions on their own because they depended on a shared state. The third seam solved this by passing the current score state into each function and then returning the updated score. This made testability for each turn easier, since they could be tested separately without worrying about the global scores dictionary.

### What I think now
I think that this exercise, so far, has been the toughest one. To make the code testable, there were many steps to take before it was truly ready for unit testing. But with this exercise, I gained a better understanding of where to start and how to approach making code testable by taking small steps and using seams.

## 6 Clean code

<!-- Names, functions, structure, smells and refactorings: the code you made cleaner, and the rules you broke. -->

### What I did
I started by going through the code top to bottom, looking for smells in the code such as, hard to understand variable names, magic numbers, comments that does not tell the truth, long if-elif chanins and functions that does more than they should.

After finding some smells I wrote them down in notepad that I had open beside me while working. I then moved on to the easiest part of the refactoring, renaming one-letter variables and changing the name of a function to make it clearer what it actually is or does. The changes can be seen in these following commits -> [06c7973](https://github.com/LeoEngQva/A3-TestDrivenDevelopment/commit/06c797387e3bdcf2cad2027d466cebdd8200285c), [87f09b7](https://github.com/LeoEngQva/A3-TestDrivenDevelopment/commit/87f09b707feccbd55a458355eb42895d05bf00a1), [fd012aa](https://github.com/LeoEngQva/A3-TestDrivenDevelopment/commit/fd012aaae93c1903fb9aa3cd2c067f4d0f4f8ff7), [0ce6bb5](https://github.com/LeoEngQva/A3-TestDrivenDevelopment/commit/0ce6bb5d6b3a8bb494477e559478ef88ed21509e)

After renaming I moved on to splitting a variable that was used through all of the method [4a2c03a](https://github.com/LeoEngQva/A3-TestDrivenDevelopment/commit/4a2c03ae14fbd0e66c04dfe914f0759f389cec45) I ended up splitting it into three different variables instead of the one. I also unpacked the tuples from order and gave every line a variable name to make it easier to follow. [bea711b](https://github.com/LeoEngQva/A3-TestDrivenDevelopment/commit/bea711b23e5118d9e9011a78119f01df8356abfe)

I then removed the magic numbers and gave them constants at the top of the file, this will make it easier to change E.G the constant ```DELIVERY_FEE``` as it only needs to be changed in one place instead of looking through the code and find where it needs to be changed [f8fd5b7](https://github.com/LeoEngQva/A3-TestDrivenDevelopment/commit/f8fd5b70489fdc326b808bb4611b0c5370bc15a2) it also makes the code easier to understand as it says what it is. The rest of the refactorings were extractions to make readability easier and let functions only handle one thing.

### An open question
I believe that the refactoring that made the biggest differance was the renaming of the one-letter variables because before renaming it made no sense what they were or what they held, the refactoring that made the least differance were probably some of the extractions for example [f550a6b](https://github.com/LeoEngQva/A3-TestDrivenDevelopment/commit/f550a6b8d946edbcf17d9af33ea24daf13afe3bb) where i extracted the VAT calculation into a one-line method that ```receipt()``` then calls this could probobaly been left as it was since it did not really make any differance for readability or testability.

### What I think now
I think this was a fun exercise because it really showed the importance of correctly nameing variables and functions. At first I felt like nothing made any sense but after some reading and following variables and renaming them it made a lot more sense what the variables does and what it is.

## 7 Metrics

<!-- The numbers from ruff, radon, complexipy and coverage: what they showed, and what they did not. -->

### What I did
For this exercise I got to familiarize myself with the metric tools, I looked at the metrics from before refactoring compared to after refeactoring. I also built a table to make the comparison easier to look at. After making the table I got to dive into what the numbers say and what the numbers do not say.

### An open question
What surprised me the most was that the maintainability index decreased from 58.05 to 50.30 after refactoring, even though I expected it to improve. I now understand that a lower maintainability index does not necessarily mean the code is less readable, especially when refactoring increases the number of lines.

Renaming variables in 07 made the code much easier to understand, but it did not change any of the metrics

I would not necessarily trust a colleague blindly just because the metrics look good, since relying only on numbers can be misleading. For example, the maintainability index can increase simply by adding comments to the code, even if those comments do not provide any useful information. I would ask what changes they made and whether those changes actually improved the readability and maintainability of the code.

### What I think now
I think that metrics are useful before refactoring because they can show where to start. A function with high cyclomatic complexity is a good place to start looking for possibilities to refactor. I also believe that comparing metrics before and after refactoring is useful, but the numbers should be considered alongside my own understanding of what has been changed and my judgement of the code's readability and maintainability.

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
