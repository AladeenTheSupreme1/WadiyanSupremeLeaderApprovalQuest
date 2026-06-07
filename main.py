import time
import sys

def print_slow(text):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.02)
    print()

def start_game():
    print_slow("--- WADIYAN SUPREME LEADER'S GLOBAL APPROVAL QUEST ---")
    print_slow("You are the Supreme Leader of Wadiya.")
    print_slow("The United Nations is questioning your 'Aladeen' status.")
    print_slow("You must travel the globe and convince them that everything is Aladeen.")
    
    first_choice()

def first_choice():
    print_slow("\nYour first stop is New York City.")
    print_slow("A reporter asks: 'Supreme Leader, what is the status of your nuclear program?'")
    print_slow("1. Tell them it's for peaceful power and medical research (Aladeen).")
    print_slow("2. Tell them the rockets must be POINTY to be scary (Aladeen).")
    
    choice = input("> ")
    if choice == "1":
        print_slow("The reporter looks confused. 'Wait, is that Aladeen or Aladeen?'")
        print_slow("You have confused the West! Victory for Wadiya!")
        second_choice()
    elif choice == "2":
        print_slow("The world is terrified of your pointy rockets! They immediately grant you a seat at the UN.")
        second_choice()
    else:
        print_slow("That is not an Aladeen choice. Guards, take him away!")
        sys.exit()

def second_choice():
    print_slow("\nYou are at the UN. It is time for your speech.")
    print_slow("You notice the microphone is not pointy.")
    print_slow("1. Demand a pointy microphone immediately.")
    print_slow("2. Use the round microphone but call it 'Aladeen'.")
    
    choice = input("> ")
    if choice == "1":
        print_slow("The UN spends 6 hours finding a pointy microphone. You have successfully delayed their resolution against you!")
        victory()
    elif choice == "2":
        print_slow("You speak into the round microphone. Everyone is infected by your confidence.")
        print_slow("The vote is in: 100% of the world agrees that you are Aladeen.")
        victory()
    else:
        print_slow("Execution is the only answer for such a choice.")
        sys.exit()

def victory():
    print_slow("\nCONGRATULATIONS!")
    print_slow("The world has recognized your Supreme Aladeen Status.")
    print_slow("Wadiya is glorious, and the rockets are pointy enough.")
    print_slow("THE END.")

if __name__ == "__main__":
    start_game()
