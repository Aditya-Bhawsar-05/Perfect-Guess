import random
n = random.randint(1, 100)
a =-1
guesses = 1
print("Perfect Guessing Game!")
while (a!=n):
    a = int(input("Enter your number : "))
    if(a >n):
        print("Too High")
    elif(a < n):
        print("Too Low")
    guesses +=1

print(f"Congratulations! You guessed the number {n} in {guesses} guesses:)")