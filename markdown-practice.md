Markdown practice
=================

# The dice example
This is a documentation of my findings and thoughts about the dice game example given to me as an exercise in the course Methods for Sustainable Programming at Högskolan Kristianstad.

## What it does
The game rolls a die five times and then adds the rolled values together and gives you a total score.

* `class Die`: Represents a single six-sided die and is also responsible for generating random values when the `roll()` method is called.
* `class Hand`: Represents a collective of dice that has been rolled. The `roll()` method rolls all dice and returns their respective values and the `total()` method sum all the dice together and returns all the values added together.

*Source files:*
[`Dice.py`](src/dice/dice.py)
[`__main__.py`](src/dice/__main__.py)

## The code
```python
import random


class Die:
    """A die with a number of sides, six by default."""

    def __init__(self, sides: int = 6, rng: random.Random | None = None) -> None:
        if sides < 2:
            raise ValueError(f"a die needs at least 2 sides, got {sides}")
        self.sides = sides
        self._rng = rng or random.Random()
        self.value: int | None = None
```
This method in the `Die` class i found interesting because the `__init__()` method is used to assign values to object properties or to perform operations that are neccessary in object creation when you do Object-Oriented Programming in **Python**.

## Measurements
| Method | Cyclomatic complexity | Cognitive complexity |
|---|---:|----:|
|`Die.roll()`|1|0|
|`Die.__init__()`|3|2|
|`Hand.roll()`|2|0|
|`Hand.total()`|3|1|
|`Hand.__init__()`|3|1|

To get metrics run the following command in your bash terminal:
```
$ uv run poe metrics
```

## Test coverage
![Coverage report for the dice package: every line is run by a test](img/coverage.png)

*Figure 1. The coverage report for `dice.py`. Every line is green: the tests run all of it, the error for a die
with too few sides too.*

## Diagrams
**Class Diagram:**
```mermaid
classDiagram
Hand *-- Die
class Hand {
    + list dice
    + random rng
    + roll() list
    + total() int
}

class Die {
    + int sides
    + int value
    + random rng
    + roll() list
}
```
**Flowchart:**

```mermaid
flowchart TD
    A["uv run python -m dice"] --> B["main()"]

    B --> C["Hand()"]
    C --> D["Hand.__init__()"]
    D --> E["Create 5 Die objects"]

    E --> F["hand.roll()"]
    F --> G["Hand.roll()"]

    G --> H["Die.roll() for each die"]
    H --> I["randint(1,6)"]
    I --> J["Store value in die.value"]
    J --> K["Return list of values"]

    K --> L["hand.total()"]
    L --> M["sum(die.value)"]

    M --> N["print(...)"]
    N --> O["You rolled: x x x x x = total"]

```