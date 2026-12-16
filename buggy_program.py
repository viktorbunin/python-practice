# buggy_program.py — Contains 4 bugs. Find and fix them all.

def calculate_stats(numbers): #bug 1 missing colon (SyntaxError) at the end of the function definition. Found myself.
    total = sum(numbers)
    count = len(numbers)
    average = total / count
    
    above_average = []
    for num in numbers:
        if num > average: #bug 2 missing colon (SyntaxError) at the end of the if statement. Found myself.
            above_average.append(num)
    
    return {
        "total": total,
        "average": average,
        "above_average": above_average,
        "above_count": len(above_average)
    }

scores = [85, 92, 78, 95, 88, 70, 93] #bug 4, the 70 should be an int, not a str (TypeError). Found myself.
result = calculate_stats(scores)

print(f"Total: {result['total']}")
print(f"Average: {result['average']}") #bug 3, average should be in quotes given it's the field we want in the result arrays. This would be a NameError because no quotes makes it a variable, but there is no variable with that name.
print(f"Above average: {result['above_count']} scores")
