
forest = [
    ["You find rubbish in the park. What should you do?",
     ["Burn it", "Sort and recycle it", "Leave it there"],
     2, "Recycling badge"],
    ["The forest needs new trees. Which trees should you plant?",
     ["Native trees suitable for the area", "Plastic trees", "Any invasive species"],
     1, "Tree seedlings"],
    ["Animals need a safe habitat. How can you help?",
     ["Remove all plants", "Build more roads", "Protect their habitat"],
     3, "Forest guardian badge"]
]
water = [
    ["Plastic waste is floating in the river. What is your plan?",
     ["Organise a safe cleanup", "Add more plastic", "Ignore the waste"],
     1, "Cleanup kit"],
    ["A pipe is leaking clean water. What should you do?",
     ["Keep the water running", "Report the leak for repair", "Hide the leak"],
     2, "Water conservation badge"],
    ["How can the city reduce water pollution?",
     ["Dump oil into drains", "Throw chemicals into rivers", "Treat wastewater properly"],
     3, "Clean water certificate"]
]
energy = [
    ["The city needs renewable energy. Choose a source.",
     ["Coal", "Solar power", "Diesel"],
     2, "Solar panel"] ,
    ["An empty building has lights on. What should you do?",
     ["Switch off unnecessary lights", "Turn on more lights", "Ignore them"],
     1, "Energy saving badge"],
    ["How can residents reduce transport emissions?",
     ["Drive alone everywhere", "Leave engines running", "Use public transport"],
     3, "Clean energy certificate"]
]


def choose_option(options):
    # Display a numbered list and return a valid choice.
    for number in range(len(options)):
        print(str(number + 1) + ".", options[number])
    while True:
        choice = input("Choose: ").strip()
        if choice.isdecimal() and len(choice) <= 2:
            if 1 <= int(choice) <= len(options):
                return int(choice)
        print("Invalid choice. Try again.")


def choose_route(player):
    print("\nChoose your mission:")
    choice = choose_option(["Forest route", "Water route", "Energy route"])
    names = ["Forest", "Water", "Energy"]
    player.route = names[choice - 1]
    print("You selected the", player.route, "route.")


def get_challenges(route):
    if route == "Forest":
        return forest
    elif route == "Water":
        return water
    else:
        return energy


def play_challenge(player, challenge):
    print("\nChallenge", player.stage + 1)
    print(challenge[0])
    options = challenge[1] + ["Return to main menu"]
    choice = choose_option(options)
    if choice == 4:
        return False
    if choice == challenge[2]:
        print("Correct! You helped the city.")
        player.score += 10
        player.inventory.append(challenge[3])
        player.stage += 1
    else:
        print("That choice would harm the environment. Try again.")
        player.score = max(0, player.score - 2)
    return True


def play_mission(player):
    if player.route == "":
        choose_route(player)
    challenges = get_challenges(player.route)
    while player.stage < len(challenges):
        keep_playing = play_challenge(player, challenges[player.stage])
        if not keep_playing:
            return
    print("\nMISSION COMPLETED!")
    print(player.name, "you successfully completed the", player.route, "route!")
    print("Your work helped make the city more sustainable.")
    player.show_status()
