name = input("Enter your name:")
grade = int(input("What grade did you get? (0-100):"))

if grade >= 90:
    print(f"Congratulations {name}! You passed with an A!")
elif grade >= 80:
    print(f"Good job {name} on passing with a b! Lets improve to an A next time!")
elif grade >= 70:
    print(f"Good job {name}! You barely passed with a C! Lets work on improving to a higher grade next time.")
elif grade >= 60:
    print(f"I'm sorry {name} you have failed with a d. Lets go back and deepen your understanding.")
else:
    print(f"I am sorry {name} but you have failed the assignment completely. lets go back to the beginning to make sure you truly grasp the content.")