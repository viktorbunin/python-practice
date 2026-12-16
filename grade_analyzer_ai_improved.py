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