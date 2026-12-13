# python-100-programs

100 small, standalone Python programs, from beginner to intermediate.
Each file in `programs/` runs on its own with no setup (except 100, which needs Flask).

## How to run

    python3 programs/002_fizzbuzz.py

## What's inside

| Programs | Topic | Examples |
|----------|-------|----------|
| 001-010 | Basics | FizzBuzz, palindrome, prime checker, calculator |
| 011-025 | Strings | Caesar cipher, anagram checker, pig latin, compression |
| 026-045 | Numbers and math | GCD/LCM, Roman numerals, quadratic solver, Pascal's triangle |
| 046-065 | Lists and data structures | Sorting, binary search, stack, queue, linked list |
| 066-080 | Files and text | CSV/JSON, log analyzer, todo app, duplicate file finder |
| 081-090 | Games | Hangman, tic-tac-toe, blackjack-lite, text snake |
| 091-100 | Small projects | Weather API, chatbot, habit tracker, Markdown to HTML, Flask app |

## Notes

- Programs that save data (todo, notes, diary, contacts, expenses, habits) store it in hidden files in your home folder, never inside this repo.
- File tools (`070_file_organizer.py`, `080_bulk_rename.py`) only print a plan unless you pass `--apply`.
- Program 100 needs Flask: `pip install flask`.

## How it was built

Commits were created with [ai-autocommit](https://github.com/OsaN7/ai-autocommit), a local tool that writes commit messages with a free Ollama model.

## Part 2: Intermediate (101-130)

| Programs | Topic | Examples |
|----------|-------|----------|
| 101-105 | Object-oriented programming | Bank account, shapes, vector math, inheritance |
| 106-112 | Pythonic features | Decorators, generators, context managers, dataclasses, memoization |
| 113-121 | Algorithms | Sorting, BST, Tower of Hanoi, N-Queens, permutations, BFS |
| 122-130 | Graphs, DP and utilities | DFS, Dijkstra, LCS, knapsack, regex, spiral matrix |

## Part 3: Algorithms and projects (131-180)

| Programs | Topic | Examples |
|----------|-------|----------|
| 131-140 | Strings and text | Longest palindrome, Levenshtein distance, Morse code, slugify |
| 141-150 | Data structures | Min-heap, trie, LRU cache, hash table, union-find, matrix class |
| 151-160 | Math and numbers | Sieve, modular exponent, base converter, Monte Carlo pi, happy numbers |
| 161-170 | Dynamic programming and graphs | Coin change, LIS, Kadane, topological sort, flood fill, sudoku validator |
| 171-180 | Small projects | Password strength, text adventure, ATM, expression evaluator, CLI todo |

## Part 4: Standard library, algorithms and simulations (181-230)

| Programs | Topic | Examples |
|----------|-------|----------|
| 181-190 | Standard library tour | Counter, itertools, namedtuple, deque, reduce, argparse |
| 191-200 | Recursion and backtracking | Subsets, N-parentheses, word search, maze BFS, sudoku solver |
| 201-210 | Text and regex | Date extraction, template engine, log parser, text diff |
| 211-220 | Simulations | Bank queue, Game of Life, birthday paradox, Monty Hall |
| 221-230 | Utilities | Folder size report, rate limiter, event emitter, state machine |

## Part 5: Puzzles, data analysis and design patterns (231-280)

| Programs | Topic | Examples |
|----------|-------|----------|
| 231-240 | Array and interval puzzles | Trapping rain water, merge intervals, jump game, house robber |
| 241-250 | Data analysis | Moving average, percentiles, regression, outliers, pivot table |
| 251-260 | Design patterns | Singleton, observer, strategy, factory, builder, mixins |
| 261-270 | Encoding and security basics | Base64, password hashing, Vigenere, Luhn, secure tokens |
| 271-280 | Everyday programs | Parking fee, electricity bill, free time slots, study planner |
