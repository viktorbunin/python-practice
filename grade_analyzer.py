scores = [88, 45, 92, 67, 73, 95, 81, 56, 78, 100, 62, 85, 90, 38, 71]
grades = {}

for score in scores:
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"

    grades[score] = grade

total_scores = len(scores)
average_score = sum(grades.keys()) / total_scores
highest_score = max(grades.keys())
lowest_score = min(grades.keys())
passing = len([score for score in grades.keys() if score >= 60])
failing = len([score for score in grades.keys() if score < 60])

got_a = len([value for key, value in grades.items() if value == "A"])
got_b = len([value for key, value in grades.items() if value == "B"])
got_c = len([value for key, value in grades.items() if value == "C"])
got_d = len([value for key, value in grades.items() if value == "D"])
got_f = len([value for key, value in grades.items() if value == "F"])


print("=== Grade Analyzer ===")
print(f"Total scores: {total_scores}")
print(f"Average: {average_score:.1f}")
print(f"Highest score: {highest_score}")
print(f"Lowest: {lowest_score}")
print(f"Passing: {passing} ({passing / len(grades) * 100:.1f}%)")
print(f"Failing: {failing} ({failing / len(grades) * 100:.1f}%)")

print("\nGrade Distribution:")
print(f"A: {got_a} students")
print(f"B: {got_b} students")
print(f"C: {got_c} students")
print(f"D: {got_d} students")
print(f"F: {got_f} students")

print("\n--- Add More Scores ---")

while True:
    user_input = input("Enter a new score (or type 'done' to finish): ")
    if user_input.lower() == 'done':
        break
    try:
        new_score = int(user_input)
        if new_score < 0 or new_score > 100:
            print("Please enter a valid score between 0 and 100.")
            continue

        scores.append(new_score)
        print(f"Updated average: {sum(scores) / len(scores):.1f}")
    except ValueError:
        print("Please enter a valid integer score.")

print(f"\nFinal average: {sum(scores) / len(scores):.1f}")