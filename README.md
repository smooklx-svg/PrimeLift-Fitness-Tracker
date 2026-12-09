# PrimeLift Bench Max Tracker

## Project Overview

I developed PrimeLift as a Python command-line application that tracks bench press performance, calculates training volume, and estimates a user's one-repetition maximum (1RM).

This project combines strength training with practical programming concepts to provide a simple way to evaluate workout performance.

## Features

- Record multiple bench press sets, weights, and repetitions.
- Calculate total completed sets, repetitions, and training volume.
- Identify the heaviest recorded set.
- Estimate one-repetition maximum using the Epley formula.
- Compare estimated strength against a previous personal record.
- Validate user input and handle invalid entries.

## Technology Stack

- Python 3
- Command-line interface (CLI)
- Git and GitHub

No external Python packages are required.

## Technical Implementation

| Programming Concept | Application |
|---|---|
| Functions | Organizes program execution |
| Lists | Stores valid workout entries |
| Loops | Processes multiple sets |
| Conditional statements | Evaluates input and performance |
| Exception handling | Handles invalid numerical entries |
| Arithmetic operations | Calculates training volume and estimated strength |
| Formatted strings | Displays workout results |

## Calculation Methods

### Training Volume

Total training volume is calculated by multiplying the weight by the repetitions for each valid set and adding the results.

### Estimated One-Rep Maximum

The application uses the Epley formula:

Estimated 1RM = Weight × (1 + Repetitions / 30)

The calculation uses the heaviest valid set and rounds the result to the nearest integer.

## Installation and Execution

Python 3 must be installed.

Clone or download the repository, navigate to the project directory, and run:

```bash
python3 PrimeLift.py
```

Follow the prompts to enter workout data and optionally compare the estimated maximum against a previous personal record.

## Application Testing

I tested the application using four bench press sets and a previous maximum of 325 lbs.

### Test Input

| Set | Weight (lbs) | Repetitions |
|---|---:|---:|
| 1 | 135 | 10 |
| 2 | 185 | 12 |
| 3 | 225 | 8 |
| 4 | 315 | 3 |

### Test Results

| Metric | Result |
|---|---:|
| Total sets | 4 |
| Total repetitions | 33 |
| Total training volume | 6,315 lbs |
| Estimated bench max | 346 lbs |
| Previous bench max | 325 lbs |

The application successfully processed the workout entries, calculated performance metrics, and displayed a positive progress message.

![PrimeLift Application Execution](screenshots/PrimeLiftTracker.png)

## Project Structure

```text
PrimeLift-Fitness-Tracker/
├── screenshots/
│   └── PrimeLiftTracker.png
├── PrimeLift.py
└── README.md
```

## Limitations

- Workout data is stored in memory during execution.
- Previous workout sessions are not saved.
- Strength estimates are based on the heaviest valid set rather than the highest calculated 1RM across all sets.
- Estimated maximums are approximations rather than measured results.

## Future Development

- Persistent workout history.
- CSV data storage and export.
- Support for additional exercises.
- Performance visualization.
- Automated unit testing.
- Improved one-repetition maximum calculations.

## Author

Dominic Staton
