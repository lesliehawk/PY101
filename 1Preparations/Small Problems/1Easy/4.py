# Build a program that asks the user to enter the length and width of a room, 
# in meters, then prints the room's area in both square meters and square feet.

# Note: 1 square meter == 10.7639 square feet

# SQ_METERS_TO_FEET = 10.7639

# def area_sq_meters(length, width):
#     return length * width

# def area_sq_feet(length, width):
#     return round(length * width * SQ_METERS_TO_FEET, 2)

# print("Enter the metric length of the room:")
# room_length = int(input())
# print("Enter the metric width of the room:")
# room_width = int(input())

# area_in_meters = area_sq_meters(room_length, room_width)
# area_in_feet = area_sq_feet(room_length, room_width)

# print(f'The area of the room is {room_in_meters} square meters.')
# print(f'The area of the room is {room_in_feet} square feet.')

# Refactor/Further Exploration:

# choice validation
while True:
    unit = input("Would you like to measure in meters or feet? ").strip().lower()

    if unit in ("meters", "feet"):
        break

    print('Invalid input. Please enter "meters" or "feet".')

print(f"You chose: {unit}")

length = float(input(f"Enter the length of the room in {unit}: "))
width = float(input(f"Enter the width of the room in {unit}: "))

if unit == 'meters':
    area = length * width
elif unit == 'feet':
    area = length * width * 10.7639

print(f"The area of the room is {area:.2f} square {unit}.")