med=input("Do you have medical certificate? (y/n): ")
att=int(input("Enter you attendance (number only): "))

if med == "y":
    print("You are allowed to sit in the exam")
elif med == "n":
    if att>75:
        print("You are allowed to sit in the exam")
    else:
        print("You are not allowed to sit in the exam")