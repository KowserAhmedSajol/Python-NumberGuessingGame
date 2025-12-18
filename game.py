import random

RandomNumber = random.randrange(1,200)

SelectedNumber  = int(input("Please Select a Number between 1 to 200: "))

if RandomNumber == SelectedNumber:
    print('Congratulations')
else:
    print('Wrong.! The random number was:',RandomNumber)
# print(RandomNumber)