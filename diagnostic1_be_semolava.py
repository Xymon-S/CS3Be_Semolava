Mars = 0.38
Jupiter = 2.34
The_Moon = 0.16

int(input)

def calculate_space_weight(earth_weight, destination):
    if destination == Mars:
        return earth_weight * destination
    elif destination == Jupiter:
        return earth_weight * destination
    elif destination == The_Moon:
        return earth_weight * destination
    else:
        print("Input is invalid. Please try again and provide a valid input.")

## Example Function:
print(calculate_space_weight(40, "Mars"))