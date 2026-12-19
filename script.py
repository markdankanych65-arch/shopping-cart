print("Welcome to the Grocery store, You have a spare 100$, your mom asked you if you could buy groceries, here is the needed list for the produce")
print("Bananas, Apples, Bread, Burger Meat, Takis")
print("If you dont bring the right items home, you lose your money and the game, if you get the right items, you get a surprise from your mom so play to the end.")
running = True
my_grocerystore = ["Bread", "Cheese", "Pub subs", "Chicken Soup", "Ready mac n Cheese", "Sparkling Ice", "Apples", "French Fries", "Burger Meat," "Dorito Dynamites", "Takis"]
temp_groc = []
correct_items = 0



money = 100
while running: 
  person = input("What is the first item your mom asked you to get on the list?")

  if person == "Bread":
    money -= 10
    correct_items +=1
    print("Good job that is the right item you need to get")
    temp_groc.append(person)
  else:
    money -= 20
    temp_money = 20
    print("You lost ${temp_money} and you have ${money} remaining")


  
  person2 = input("What is the second item your mom asked you to get on the list?")

    
  if person2 == "Cheese":
    money -= 10
    correct_items +=1
    print("Good job that is the right item you need to get")
    temp_groc.append(person2)
  else:
    money -= 20
    temp_money = 20
    print("You lost ${temp_money} and you have ${money} remaining")



  person3 = input("What is the third item your mom asked you to get on the list?")

  if person3 == "Pub subs":
    money -= 10
    correct_items +=1
    print("Good job that is the right item you need to get")
    temp_groc.append(person3)
  else:
    money -= 20
    temp_money = 20 
    print("You lost ${temp_money} and you have ${money} remaining")



  person4 = input("What is the fourth item your mom asked you to get on the list?")

if person4 == "Chicken soup"
  money -= 10
  correct_items += 1
  print("Good job that is the right item you need to get")
else:
  money -= 20
  temp_money = 20
  print("You lost 

  
  
