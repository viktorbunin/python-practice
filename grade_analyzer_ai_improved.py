from collections import Counter

def get_grade(score):
    """Return the letter grade for a numeric score."""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

def analyze_scores(scores):
    """Print statistics and grade distribution for a list of scores."""
    if not scores:
        print("No scores to analyze.")
        return

    total = len(scores)
    average = sum(scores) / total
    highest = max(scores)
    lowest = min(scores)

    grades = [get_grade(score) for score in scores]
    grade_counts = Counter(grades)

    passing = sum(1 for score in scores if score >= 60)
    failing = total - passing

    print("=== Grade Analyzer ===")
    print(f"Total scores: {total}")
    print(f"Average: {average:.1f}")
    print(f"Highest score: {highest}")
    print(f"Lowest: {lowest}")
    print(f"Passing: {passing} ({passing / total * 100:.1f}%)")
    print(f"Failing: {failing} ({failing / total * 100:.1f}%)")

    print("\nGrade Distribution:")
    for letter in "ABCDF":
        count = grade_counts.get(letter, 0)
        print(f"{letter}: {count} students")

# Starting data
scores = [88, 45, 92, 67, 73, 95, 81, 56, 78, 100, 62, 85, 90, 38, 71]

analyze_scores(scores)

print("\n--- Add More Scores ---")

while True:
    user_input = input("Enter a new score (or type 'done' to finish): ").strip()
    if user_input.lower() == "done":
        break

    try:
        new_score = int(user_input)
        if not 0 <= new_score <= 100:
            print("Please enter a valid score between 0 and 100.")
            continue

        scores.append(new_score)
        print(f"Updated average: {sum(scores) / len(scores):.1f}")
    except ValueError:
        print("Please enter a valid integer score.")

print(f"\nFinal average: {sum(scores) / len(scores):.1f}")
# Optionally re-print the full analysis:
# analyze_scores(scores)


# The first thing it did was to catch a bug in the code I wrote. I used a dictionary to pair numeric and letter grades, but this was a mistake because if two students get the same score, it'll only be saved once, since dictionaries only hold unique values. I did math on my dictionary, but the AI suggests using the scores list as the source of truth.
# It then defined functions that I was previously just writing out as code. It started with the get_grade function so you could easily get a letter grade based on a numeric score. Then it defined an analyze_scores function that did all the calculations and also printed the report. It also caught an edge case so the function could gracefully handle being passed a list with zero scores.
# It also changed how I was counting how many students got each grade. Before I created a variable to hold how many As, Bs, etc. there were. It instead imported a counter tool from the collections module and defined a new variable so that grade_counts = Counter(grades). Then it created a loop so that for each letter in "ABCDF" it would find that letter in grade_counts and printf to show the count of that letter to show how many students received that grade.
# Also a small thing is that it counted failing by subtracting passing from total, rather than doing two list reads as I was previously doing.
# When it came time to add more scores thankfully there were fewer changes. It added a .strip to the input to catch edge cases and cleaned up my or statement to be instead if not 0 <= new_score <= 100 but otherwise left it unchanged.

# I accepted all the code and verified it still runs.