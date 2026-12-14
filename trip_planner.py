destination = input("Enter your destination: ")
distance = float(input("Enter the distance to your destination in miles: "))
efficiency = float(input("Enter your vehicle's fuel efficiency in miles per gallon: "))
gas_price = float(input("Enter the current price of gas per gallon: "))
num_of_nights = int(input("Enter the number of nights you will be staying: "))
avg_nightly_rate = float(input("Enter the average nightly rate for your accommodation: "))
daily_food_budget = float(input("Enter your daily food budget: "))

gallons_needed = distance / efficiency
fuel_cost = gallons_needed * gas_price
accommodation_cost = num_of_nights * avg_nightly_rate
food_cost = (num_of_nights + 1) * daily_food_budget

total_trip_cost = fuel_cost + accommodation_cost + food_cost

print("=== Road Trip Budget Planner ===")
print(f"\nDestination: {destination}")
print(f"Distance: {distance:.2f} miles")

print("\n--- Cost Breakdown ---")
print(f"{f'Gas ({gallons_needed:.2f} gal @ ${gas_price:.2f}/gal):':<35} ${fuel_cost:.2f}")



                 
print(f"{f'Hotel ({num_of_nights} nights @ ${avg_nightly_rate:.2f}):':<35} ${accommodation_cost:.2f}")
print(f"{f'Food ({num_of_nights + 1} days @ ${daily_food_budget:.2f}):':<35} ${food_cost:.2f}")
print("-----------------------------")
print(f"{f'Estimated Total:':<35} ${total_trip_cost:.2f}")





# print(f"{f'Gas ({gallons_needed:.2f} gal @ ${gas_price:.2f}/gal):':<45} ${fuel_cost:>8.2f}")
# print(f"{f'Hotel ({num_of_nights} nights @ ${avg_nightly_rate:.2f}):':<45} ${accommodation_cost:>8.2f}")
# print(f"{f'Food ({num_of_nights + 1} days @ ${daily_food_budget:.2f}):':<45} ${food_cost:>8.2f}")
# print("-" * 55)
# print(f"{'Estimated Total:':<45} ${total_trip_cost:>8.2f}")


