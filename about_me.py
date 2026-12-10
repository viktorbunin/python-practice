first_name = "Viktor"
last_name = "Bunin"
age = 34
city = "Brooklyn"
current_job = "Protocol Specialist"
reason_to_code = "I want to be more adept at using technology. I feel hamstrung because I don't know how to code. I want to be able to create my own tools and automate tasks."
fun_fact = "I used to be a professional ballroom dancer"

print("=" * 40)
print((" " * 10), "Student Profile") #added spacing for formatting
print("=" * 40)

print("Name: ", first_name, last_name)
print("Age:  ", age)
print("City: ", city)
print("Current Job: ", current_job)

print("\nReason to Code:") # need new lines each time
print(reason_to_code)

print(f"\nFun Fact: {fun_fact}")
print("=" * 40)