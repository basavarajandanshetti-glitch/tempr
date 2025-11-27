# Temperature Alert Program

import sys

# If temperature is passed as command-line argument
if len(sys.argv) == 2:
    temperature = float(sys.argv[1])
    print("User provided temperature value")
else:
    # Default temperature
    temperature = 25.0
    print("Default temperature used")

# Temperature alert logic
if temperature < 15:
    alert = "Cold"
elif temperature <= 30:
    alert = "Normal"
else:
    alert = "Hot"

print("Temperature:", temperature, "°C")
print("Alert:", alert)
