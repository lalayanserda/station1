
import random
def Adam_And_Yeva():
    print("Welcome to Heaven!")
    user_personage1 = input("Type 'Adam' to enter: ")
    user_personage2 = "Yeva"

    if user_personage1 == "Adam":
        print(f"Hello! {user_personage1}, the first man")
    elif user_personage2 == "Yeva":
        print(f"Hello! {user_personage2}, the first woman")

    journey =input("Do you want to start your journey? (YES/NO): ")
    if journey == "YES":
        print("Gates are opening... You walk into the yard.")
        print("You see the big beautiful tree of knowledge in the middle of the yard.")
        print("God comes to you and says: You can eat the fruit of any tree in the yard, but not the fruit of the tree of knowledge, because if you eat it, you will be expelled from Heaven.")
        print("You look at the tree of knowledge and see the delicious fruit hanging from its branches. You feel a strong temptation to eat it, but you also remember God's warning.")
        print("After a while, you decide to sit under the tree and rest. You close your eyes and start to dream.")
        # Now the snake appears!
        action = input("A silver snake appears! Do you 'talk' or 'run'? ")
        if action == "talk":
            print(f"The snake whispers: {user_personage1},{user_personage2}, why are you so afraid of eating the fruit?") 
            user_responce=input("God forbid me to eat the fruit, but I really want to try it! ")
            print("The snake says: Why are you listening to God? He doesn't want you to be like him!") 
        

        user_decision = input("Do you listen to the snake? (YES/NO): ")
        if user_decision == "YES":

         print(f"Oh no {user_personage1} eats the fruit and is expelled from Heaven!")
        elif user_decision == "NO":
            print("You refuse! the snake gets angry and lunges at you!")
            print("A battle begins! You grab a heavy fruit to attack?")
        if action == "attack":    
            print("You attack the snake with the fruit and defeat it! You win!")
        elif action == "escape":     
            print("You try to run away, but the snake is too fast and catches you. Game Over")

        while True: 
            Adam_And_Yeva()
        action = input("do you want to try again? (Yes/No):")
        if action == "Yes":
            print("You decide to try again. The gates open and you walk back into the yard.")
            if action == "No":
                print("You decide not to try again. You quietly walk back to the gates and Leave Heaven.Game Over.")
                Adam_And_Yeva()

def Space_Adventure():
    print("Welcome to Space Adventure!")
    user_name = input("What is your name, space explorer? ")
    print(f"Hello, {user_name}! Get ready for an intergalactic adventure.")
    planets = ["Mars", "Venus", "Jupiter", "Saturn"]
    random_planet = random.choice(planets)
    print(f"You are on a mission to explore {random_planet}!")
    action = input("Do you want to 'land' or 'orbit' the planet? ")
    if action == "land":
        print(f"You successfully land on {random_planet} and discover new alien life forms! You win!")
    elif action == "orbit":
        print(f"You orbit around {random_planet} and encounter a meteor shower! Game Over.")
        Space_Adventure()
                  
    while True:
        print("---STORY MENU---")
        print("1. Play Adam and Yeva")
        print("2. Play Space Adventure")
        print("3. Exit")
        choice = input("Choose a story to play (1-3): ")
        if choice == "1":
            Adam_And_Yeva()
        elif choice == "2":
            Space_Adventure()
        elif choice == "3":
            print("Thanks for playing!")
            break
        else:
            print("Invalid choice. Please try again.")

            

        

    
    
    



    


    