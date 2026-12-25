# Task 4 – Movie Recommendation System

## Objective
Create a simple recommendation system that suggests movies based on user preferences. This project uses content-based filtering.

## Technology
- Python 3
- Sets and list processing
- Content-based filtering

## Run
```bash
python main.py
```

## How it works
Each sample movie has a set of genres. The user enters preferred genres. The program compares those preferences with each movie's genres and counts the overlaps. Movies with more matching genres are ranked first. An optional watched movie is excluded from the results.

## Example
Input:
```text
action, sci-fi
```
The system can recommend titles such as Avengers: Endgame and Inception because their genre tags overlap with the preferences.

## Dataset note
This is a small, manually defined demonstration dataset included in `main.py`. It is intended to demonstrate the recommendation approach, not to provide personalized recommendations from a large real-world ratings dataset.
