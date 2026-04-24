# Degree Grade Calculator

A simple command-line tool that works out your weighted degree average and classification from your module marks and credit weightings. Built because I actually needed it during my first year at UWL.

## What it does

- Asks you to enter each module name, your mark (%), and the credit value
- Calculates your weighted average across all modules
- Tells you your current degree classification
- Shows a breakdown of every module so you can see which ones are dragging you down

## How to run it

You need Python 3 installed. Then just:

```bash
python grade_calculator.py
```

No external libraries needed — it uses only the Python standard library.

## Example output

```
Degree Grade Calculator
=======================

How many modules do you want to enter? 3

Module 1
  Name: Programming Fundamentals
  Mark (%): 72
  Credits: 20

Module 2
  Name: Database Systems
  Mark (%): 65
  Credits: 20

Module 3
  Name: Maths for Computing
  Mark (%): 58
  Credits: 20

Results
-------
Module                    Mark     Credits  Weighted
Programming Fundamentals  72.0%    20       1440.0
Database Systems          65.0%    20       1300.0
Maths for Computing       58.0%    20       1160.0

Total credits: 60
Weighted average: 65.0%
Degree classification: 2:1
```

## Classification bands

| Average       | Classification |
|---------------|----------------|
| 70% and above | First (1st)    |
| 60% - 69.9%   | Upper Second (2:1) |
| 50% - 59.9%   | Lower Second (2:2) |
| 40% - 49.9%   | Third (3rd)    |
| Below 40%     | Fail           |

## What I learnt building this

A friend pointed out the original version crashed if you typed a letter instead of a number. That was a good lesson — I added proper input validation after that, and now it keeps prompting until you give it something sensible.

## Author

Pratik Acharya — [github.com/PratikA20](https://github.com/PratikA20)
