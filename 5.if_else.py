# Classify a person's age group: Child (< 13), Teenager (13-19), Adult (20-59), Senior (60+).
# age = int(input("Enter the age\t"))
# if(age < 13):
#     print("Child")
# elif(age>13 and age<19):
#     print("Teenager")
# elif(age>19 and age<59):
#     print("Adult")
# else:
#     print("Senior")


# Problem: Movie tickets are priced based on age: $12 for adults (18 and over), $8 for children. Everyone gets a $2 discount on Wednesday.
# import datetime
# age = int(input("Enter the age\t"))
# today = datetime.datetime.today()
# discount = 2
# if(age>18):
#     if(today.strftime("%A")=="Friday"):
#         price = 12-discount
#         print("Total price is\t",price)
#     else:
#         print("Total price is\t",12)
# else:
    # if(today.strftime("%A")=="Friday"):
    #     price = 8-discount
    #     print("Total price is\t",price)
    # else:
    #     print("Total price is\t",8)

# Problem: Assign a letter grade based on a student's score: A (90-100), B (80-89), C (70-79), D (60-69), F (below 60).
# grade = int(input("Enter your grade\t"))
# if(grade>100):
#     print("Enter valid score")
#     exit()
# if(grade<=100 and grade>=90):
#     print("Grade : A")
# elif(grade<=89 and grade>=80):
#     print("Grade : B")
# elif(grade<=79 and grade>=70):
#     print("Grade : C")
# elif(grade<=69 and grade>=60):
#     print("Grade : D")
# else:
#     print("Grade : F")

# Problem: Suggest an activity based on the weather (e.g., Sunny - Go for a walk, Rainy - Read a book, Snowy - Build a snowman).
weather = "Sunny"
if weather == "Sunny":
    activity = "Go to walk"
elif weather == "Rainy":
    activity = "Read a book"
elif weather == "Snowy":
    activity = "Build a snowman"
print(activity)


# 1. Age Group Categorization
# Classify a person's age group: Child (< 13), Teenager (13-19), Adult (20-59), Senior (60+).
# 2. Movie Ticket Pricing
# Problem: Movie tickets are priced based on age: $12 for adults (18 and over), $8 for children. Everyone gets a $2 discount on Wednesday.
# 3. Grade Calculator
# Problem: Assign a letter grade based on a student's score: A (90-100), B (80-89), C (70-79), D (60-69), F (below 60).
# 4. Fruit Ripeness Checker
# Problem: Determine if a fruit is ripe, overripe, or unripe based on its color. (e.g., Banana: Green - Unripe, Yellow - Ripe, Brown - Overripe)
# 5. Weather Activity Suggestion
# Problem: Suggest an activity based on the weather (e.g., Sunny - Go for a walk, Rainy - Read a book, Snowy - Build a snowman).
# 6. Transportation Mode Selection
# Problem: Choose a mode of transportation based on the distance (e.g., <3 km: Walk, 3-15 km: Bike, >15 km: Car).
# 7. Coffee Customization
# Problem: Customize a coffee order: "Small", "Medium", or "Large" with an option for "Extra shot" of espresso.
# 8. Password Strength Checker
# Problem: Check if a password is "Weak", "Medium", or "Strong". Criteria: < 6 chars (Weak), 6-10 chars (Medium), >10 chars (Strong).
# 9. Leap Year Checker
# Problem: Determine if a year is a leap year. (Leap years are divisible by 4, but not by 100 unless also divisible by 400).
# 10. Pet Food Recommendation
# Problem: Recommend a type of pet food based on the pet's species and age. (e.g., Dog: <2 years - Puppy food, Cat: >5 years - Senior cat food).