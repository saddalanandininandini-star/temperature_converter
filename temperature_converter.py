def convert_temperature(temp, unit):
    if unit.upper() == 'F':
        converted = (temp - 32) * 5 / 9
    elif unit.upper() == 'C':
        converted = (temp * 9 / 5) + 32
    else:
        return "Invalid unit. Use 'F' for Fahrenheit or 'C' for Celsius."
    return round(converted, 2)

# Interactive input
temperature = float(input("Enter the temperature: "))
unit = input("Enter the unit (F for Fahrenheit, C for Celsius): ")

result = convert_temperature(temperature, unit)
print("Converted Temperature:", result)
