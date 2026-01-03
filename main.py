

#Step 2

def cfruits():
    
    fruits = ["apple", "banana", "cherry", "date"]
   
    Sfruits = [fruit.capitalize() for fruit in fruits]
    print(Sfruits)

cfruits()

#Step 1

def odd():
    
    num = int(input("Enter a number: "))
    odd_numbers = [x for x in num if x % 2 != 0]
    print(odd_numbers)

odd()
