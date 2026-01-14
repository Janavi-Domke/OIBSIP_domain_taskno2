# Simple BMI Calculator

def get_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Please enter a number greater than 0.")
            else:
                return value
        except ValueError:
            print("Invalid input! Please enter a valid number.")


# Get user input
weight = get_number("Enter your weight in kilograms: ")
height = get_number("Enter your height in meters: ")

# BMI Calculation
bmi = weight / (height ** 2)

# Categorization
if bmi < 18.5:
    category = "Underweight"
elif 18.5 <= bmi < 25:
    category = "Normal weight"
elif 25 <= bmi < 30:
    category = "Overweight"
else:
    category = "Obese"

# Display result
print("BMI RESULTS : ")
print(f"BMI: {bmi:.2f}")
print(f"Category: {category}")
