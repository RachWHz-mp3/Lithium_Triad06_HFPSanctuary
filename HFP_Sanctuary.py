from abc import ABC, abstractmethod

class Pet(ABC):
  def __init__(self, name, species, price):
    self.__name = name 
    self.__species = species
    self.__price = price

  @abstractmethod
  def trick(self):
    pass

  @abstractmethod
  def feed(self):
    pass
  
  # Getters
  @property 
  def name(self):
    return self.__name

  @property
  def species(self):
    return self.__species

  @property 
  def price(self):
    return self.__price
  
  # Setters
  @name.setter
  def name(self, new_name):
    self.__name = new_name

  @species.setter
  def species(self, new_species):
    self.__species = new_species

  @price.setter
  def price(self, new_price):
    self.__price = new_price

# Dog Subclass
class Dog(Pet): 
  def __init__(self, name, species, price):
    super().__init__(name, species, price)

  def trick(self):
    return(f"{self.name} barks and shakes your hand!")

  def feed(self):
    return(f"{self.name} is eating dog food.") 

# Cat Subclass
class Cat(Pet): 
  def __init__(self, name, species, price):
    super().__init__(name, species, price)

  def trick(self):
    return(f"{self.name} meows and rolls on the ground!")

  def feed(self):
    return(f"{self.name} is eating tuna.") 

# Owner Class
class Owner:
  def __init__(self, name, budget):
    self.pets = []
    self.__name = name
    self.__budget = budget
  
  def adopt_pet(self, pet):
    self.__budget -= pet.price
    return(f"Congrats! {pet.name} is now your pet!\nNew budget: P{self.__budget}")
    
  # Getters
  @property
  def name(self):
    return self.__name 
  
  @property 
  def budget(self):
    return self.__budget
  
  # Setters
  @name.setter
  def name(self, new_name):
    self.__name = new_name 

  @budget.setter
  def budget(self, new_budget):
    self.__budget = new_budget

# Pet Inventory 
Cat1 = Cat("Benedict", "Egyptian Mau", 5000)
Cat2 = Cat("Edward", "Calico", 1500)
Cat3 = Cat("Kim", "Ragdoll", 90000)
Dog1 = Dog("Jess", "Siberian Husky", 30000)
Dog2 = Dog("Nino", "Belgian Malinois", 30000)
Dog3 = Dog("Miguel", "Pomeranian",10000)

Pet_Inventory = [Cat1, Cat2, Cat3, Dog1, Dog2, Dog3]

# Main Interface
'''
1) Sign In 
2) Print Adoption Certificate
3) Browse Pet Shelter
4) View Adopted Pets
5) Exit
'''

def Main():
  try:
    User = Owner(name=None, budget=None)
    while True: 
        print("\n=======H.F.P Sanctuary=======\n")
        print("1. Sign In")
        print("2. Print Adoption Certificate")
        print("3. Browse Pet Shelter")
        print("4. View Adopted Pets")
        print("5. Exit\n")

        choice = str(input("Please make a selection (1-5): "))

        # CHOICE 1 --------------------------------------------------------------------------
        if choice == "1":
          print("\n________________________________________")
          print("Please follow the steps to set up your account.\n")

          while True:
            name = input("What's your name?\n:: ")

            if len(name) == 0:
              print("Name cannot be empty.\n")
              continue

            elif len(name) < 3 :
              print("Too short! Please try again.\n")
              continue 

            elif len(name) > 20 :
              print("Too long! Please try again.\n")
              continue

            elif name.isdigit():
              print("Name cannot be a number.\n")
              continue

            elif 3 <= len(name) <=20 :
              break

            else:
              print("Please input a valid name.\n")
              continue

          while True:

              budget = int(input("\nPlease input your budget for this experience.\n:: "))

              if 0 <= budget < 1500: 
                print("You are unable to afford the pets in our shop. Please return when you have at least P1500.\n")
                print("________________________________________\n")
                break

              elif budget >= 1500:
                User = Owner(name, budget)
                print("\n________________________________________")
                print(f"Welcome, {User.name}!\nBudget Remaining: P{User.budget:.2f}")
                print("________________________________________\n")
                break

              else:
                print("Invalid input. Please try again.")
                continue

        # CHOICE 2 --------------------------------------------------------------------------
        elif choice == "2":
          print("________________________________________\n")
          if User.name == None:
            print("You have not set up your account yet. Please select 1.\n")
            continue 

          else:
            pass

          if len(User.pets) == 0 :
            print("You do not have any pets yet. Proceed the pet shelter to adopt pets.")
            continue

          elif len(User.pets) > 0:
            print("=====CERTIFICATE OF ADOPTION=====")
            print(f"This document declares {User.name} a proud furparent of the following pets:\n")
            for pet in User.pets:
              print(f"{pet.name} --- {pet.species}".upper())
            print("\nThis 8th of December, 2026.\n")
            print("Signed: ")
            print("GO, H.A.\nPLOTEA, F.L.\nMARGARICO, P.A.")

          continue

        # CHOICE 3 --------------------------------------------------------------------------
        elif choice == "3":
          print("________________________________________\n")
          if User.name == None :
            print("You have not set up your account yet. Please select 1.\n")
            continue

          else:
            pass  

          print("\n=====PET SHELTER=====")
          print("NAME — SPECIES — PRICE\n")
          i = 1
          for Pets in Pet_Inventory:
            print(f"{i}. {Pets.name} - {Pets.species} - {Pets.price}")
            i += 1

          try:
            while True:
              print("\n\n________________________________________")
              print("Would you like to")
              print("A) Adopt a pet")
              print("B) Exit")
              selection = input(":: ")
              print("________________________________________\n")

              if selection == "A":
                choice = int(input("\nPlease select a pet of your liking: "))
                if choice <= 0 or choice > len(Pet_Inventory) :
                  print("Please make a valid selection.")
                  print("________________________________________\n")
                  continue

                elif Pet_Inventory[choice-1].price > User.budget or User.budget == 0:
                  print("You cannot afford this pet.")
                  print("________________________________________\n")
                  continue

                else:
                  pass

                print(f"\nYou chose {Pet_Inventory[choice-1].name}!")
                print(f"{Pet_Inventory[choice-1].name} is a/an {Pet_Inventory[choice-1].species}.")
                print(f"{Pet_Inventory[choice-1].name} costs P{Pet_Inventory[choice-1].price}.")

                confirmation = str(input(f"\nDo you, {User.name}, solemnly swear to...\n1) Feed {Pet_Inventory[choice-1].name} regularly\n2) Play with {Pet_Inventory[choice-1].name} regularly\n3) Refrain from physically abusing {Pet_Inventory[choice-1].name}\n...as his/her owner and guardian?\n\n(Y/N) :: "))
                
                if confirmation == "Y":
                  print(f"Congrats! You have successfully adopted {Pet_Inventory[choice-1].name}.")
                  User.adopt_pet(Pet_Inventory[choice-1])
                  User.pets.append(Pet_Inventory[choice-1])
                  Pet_Inventory.remove(Pet_Inventory[choice-1])
                  print(f"Remaining budget: P{User.budget:.2f}")
                  print("________________________________________")
                  print("________________________________________\n")
                  print("====Remaining Pets====")
                  print("NAME — SPECIES — PRICE\n")
                  i = 1
                  for Pets in Pet_Inventory:
                    print(f"{i}. {Pets.name} - {Pets.species} - {Pets.price}")
                    i += 1
                  continue

                elif confirmation == "N":
                  print("\nReturning to choices...")
                  print("________________________________________\n")
                  continue

                else:
                  print("Please give a valid input.")
                  continue

              elif selection == "B":
                print("\nReturning to menu...")
                print("________________________________________\n")
                break

              else:
                print("Please make a valid selection.")
                print("________________________________________\n")
                continue

          except ValueError:
            print("Please input a valid datatype.")
            continue

        # CHOICE 4 --------------------------------------------------------------------------
        elif choice == "4":
          print("________________________________________\n")

          if User.name == None :
            print("You have not set up your account yet. Please select 1.\n")
            continue

          elif len(User.pets) == 0:
            print("You do not have any pets yet. Proceed to the Pet Shelter to adopt pets.\n")
            pass

          elif len(User.pets) > 0:
            pass
          
          print(f"====={User.name}'s Pets=====")
          i = 1
          for pet in User.pets:
            print(f"{i}. {pet.name} - {pet.species}")
            i += 1

          decision = input("\n1) Feed Pets\n2) Play with Pets\n3) Exit\n:: ")
          if decision == "1":
            for pet in User.pets:
              feeding = input(f"\nFeed {pet.name}? (Y/N) :: ")

              if feeding == "Y":
                print(f"{pet.feed()}\n")

              elif feeding == "N":
                pass

              else:
                print("Please make a valid selection.")
                break

          elif decision == "2":
            for pet in User.pets:
              playing = input(f"Play with {pet.name}? (Y/N) :: ")
              if playing == "Y":
                print(f"{pet.trick()}\n")
              elif playing == "N":
                pass
              else:
                print("\nPlease make a valid selection.")
                break
          
          elif decision == "3":
            continue

          else:
            print("Please make a valid selection.")
            continue

       # CHOICE 5 --------------------------------------------------------------------------
        elif choice == "5":
          print("________________________________________\n")
          print("Thank you for choosing H.F.P Sanctuary! See you soon!")
          break

        else:
          print("\nPlease input a valid choice. (1-5 only)\n\n")
          continue
          
  except ValueError:
    print("Please input a valid datatype.")


Main()
