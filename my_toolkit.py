
def calculate_average(numbers):
    """Calculate the average of a list of numbers."""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

def find_max_and_min(numbers):
    """Find the maximum and minimum numbers in a list."""
    if not numbers:
        return None, None
    max_num = numbers[0]
    min_num = numbers[0]
    for num in numbers:
        if num > max_num:
            max_num = num
        if num < min_num:
            min_num = num
    return max_num, min_num

def count_occurrences(items, target):
    """Count the occurrences of a target item in a list."""
    occurrences = 0
    for item in items:
        if item == target:
            occurrences += 1
    return occurrences

def is_palindrome(text):
    """Check if the given text is a palindrome. First removes non-alphanumeric characters and converts to lowercase. Then reverses it. Then compares it and returns True is it's a palindrome, False otherwise."""
    cleaned_text = ""
    for char in text:
        if char.isalnum():
            cleaned_text += char.lower()

    reversed_text = ""
    for char in cleaned_text:
        reversed_text = char + reversed_text
    return cleaned_text == reversed_text

def create_report(title, scores):
    """Uses the average, max, and min functions to create a report of the scores."""
    avg = calculate_average(scores)
    max_num, min_num = find_max_and_min(scores)
    return f"Report: {title}\nAverage: {avg}\nMaximum: {max_num}\nMinimum: {min_num}"

# Test section

if __name__ == "__main__":
    # Test each function
    test_scores = [85, 92, 78, 95, 88, 70, 93]
    no_test_scores = []
    repeating_test_scores = [85, 85, 85, 85, 92, 78, 95, 88, 70, 93]
    
    print(f"Average: {calculate_average(test_scores)}")
    print(f"Max/Min: {find_max_and_min(test_scores)}")
    print(f"Count of 85: {count_occurrences(test_scores, 85)}")
    print(f"'racecar' palindrome: {is_palindrome('racecar')}")
    print(f"'hello' palindrome: {is_palindrome('hello')}")
    print()
    print(create_report("Class Scores", test_scores))

    # additional tests below
    print(f"Average of empty list: {calculate_average(no_test_scores)}")
    print(f"Max/Min of empty list: {find_max_and_min(no_test_scores)}")
    print(f"Count of 85 in empty list: {count_occurrences(no_test_scores, 85)}")
    print(f"Average of repeating list: {calculate_average(repeating_test_scores)}")
    print(f"Max/Min of repeating list: {find_max_and_min(repeating_test_scores)}")
    print(f"Count of 85 in repeating list: {count_occurrences(repeating_test_scores, 85)}")
    print(f"'123hello321' palindrome: {is_palindrome('123hello321')}")
    print(f"'123' palindrome: {is_palindrome('123')}")
    print(f"'a' palindrome: {is_palindrome('a')}")
    print(f"'A man a plan a canal Panama' palindrome: {is_palindrome('A man a plan a canal Panama')}")