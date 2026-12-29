destination=input("What is your destination? ")
total_distance= float(input("What's your total distance in miles? "))
fuel_efficiency=float(input("What's your fuel efficiency? "))
gas_price_per_gallon=float(input("What's the current price of gas? "))
nights_stayed=int(input("How many nights are you staying? "))
hotel_cost=float(input("How much to stay per night? "))
food_budget=float(input("How much per day to spend on food? "))

#Calculate

gallons_needed=total_distance/gas_price_per_gallon
total_gas_cost=gallons_needed*gas_price_per_gallon
total_hotel_cost=nights_stayed*hotel_cost
total_food_cost=(nights_stayed+1)*food_budget
grand_total=total_gas_cost+total_hotel_cost+total_food_cost

#Formatting

print(f"=== Road Trip Budget Planner ===")
print("")
print(f"Destination : {destination}")
print(f"Distance : {total_distance:.2f} miles")
print("")
print(f"{'--- Cost Breakdown ---':^29}")
print(f"Gas ({gallons_needed:.2f} gal @ ${gas_price_per_gallon}/gal):\t${total_gas_cost:.2f}")
print(f"Hotel ({nights_stayed} nights @ ${hotel_cost:.2f}):\t\t ${total_hotel_cost:.2f}")
print(f"Food ({nights_stayed+1} days @ ${food_budget:.2f}):\t\t ${total_food_cost:.2f}")
print("-"*27)
print(f"Estimated Total: \t\t${grand_total:.2f}")
