
# Types of Events in Probability

p = float(input("Enter the probability of an event: "))

if p < 0 or p > 1:
    print("Invalid Probability")

elif p == 0:
    print("Type of Event: Impossible Event")

elif p == 1:
    print("Type of Event: Certain Event")

else:
    print("Type of Event: Random Event")

    if p == 0.5:
        print("It is an equally likely event")
