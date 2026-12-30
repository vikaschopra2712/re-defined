age = int(input("Enter your age... "))
if age < 0:
    print("That's not a valid age.")
elif age < 5:
    print("Children under 5 are free.")
elif age <= 17:
    print("The ticket price is $8")
elif age <= 64:
    print("The ticket price is $12")
else:
    print("The ticket price is $7")
