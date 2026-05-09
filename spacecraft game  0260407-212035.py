import time
import random
import os

# clear screen function (mobile friendly)
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

# game intro
def intro():
    clear()
    print("="*50)
    print("🚀 WELCOME TO ROCKET LAUNCH SIMULATION 🚀")
    print("="*50)
    print("\nGoal: Launch your rocket and reach the Moon!\n")
    print("Instructions:")
    print("1. Each turn you will decide how much fuel to use (1-10 units).")
    print("2. Rocket can randomly face space obstacles (meteorites).")
    print("3. Reach altitude 100 to reach Moon.\n")
    input("Press Enter to start...")
    clear()

# rocket status
altitude = 0
fuel = 50
turn = 0

intro()

while altitude < 100 and fuel > 0:
    turn += 1
    print(f"Turn: {turn}")
    print(f"Altitude: {altitude} km")
    print(f"Fuel left: {fuel} units\n")

    # choose fuel usage
    while True:
        try:
            used = int(input("Enter fuel to burn (1-10): "))
            if 1 <= used <= 10 and used <= fuel:
                break
            else:
                print("Invalid input. Try again.")
        except:
            print("Enter a number 1-10 only.")

    # fuel burn effect
    altitude += used * random.randint(1,3)
    fuel -= used

    # random event
    event = random.randint(1, 6)
    if event == 1:
        print("\n💥 Meteorite hit! Lost 5 altitude!")
        altitude -= 5
        if altitude < 0:
            altitude = 0
    elif event == 2:
        print("\n🌬️ Solar wind pushed you up! +3 altitude!")
        altitude += 3
    else:
        print("\n🚀 Smooth flight this turn.")

    print("\n" + "-"*50)
    time.sleep(1)
    clear()

# game result
if altitude >= 100:
    print("🌕 Congratulations! You reached the Moon! 🌕")
else:
    print("💀 Rocket ran out of fuel. Mission failed.")

print(f"Final Altitude: {altitude} km, Turns taken: {turn}")