import os

# Define game rooms
def build_rooms():
    return {
        'Lawn': {
            'South': 'Entryway'
        },

        'Entryway': {
            'North': 'Lawn',
            'East': 'Central Hall',
            'item': 'Video Camera'
        },

        'Central Hall': {
            'North': 'Grand Stairway',
            'South': 'Library',
            'East': 'Map Room',
            'West': 'Entryway',
            'item': 'Rosary'
        },

        'Grand Stairway': {
            'South': 'Central Hall',
            'East': 'Oval Office',
            'item': 'Journal'
        },

        'Oval Office': {
            'West': 'Grand Stairway',
            'item': 'Restraints'
        },

        'Library': {
            'North': 'Central Hall',
            'East': 'Presidential Bedroom',
            'item': 'Book'
        },

        'Presidential Bedroom': {
            'West': 'Library',
            'villain': 'Shax'
        },

        'Map Room': {
            'North': 'Dining Room',
            'West': 'Central Hall',
            'item': 'Bible'
        },

        'Dining Room': {
            'South': 'Map Room',
            'item': 'Glass Of Water'
        }
    }

rooms = build_rooms()

# Programmatically add visited flag to each room
for room in rooms:
    rooms[room]['visited'] = False

# Define room stories for narrative purposes
story = {
    'Lawn': 'The White House lawn is eerily quiet beneath churning clouds that definitely weren’t predicted by the\n'
               'weather channel. Wind coils around you sending chills down your spine. A window slams\n'
               'shut on the White House ahead, as if the building itself just made a decision about your fate.',

    'Entryway': 'A cold draft sweeps across the polished floor despite weather reports claiming it’s a calm night.\n'
                'The air feels heavy, like something ancient is sharing the space with you. Somewhere above, a\n'
                'chandelier trembles as if nervous. You look around as you enter, finding a video camera left on a\n'
                'table, its lens cap off and pointed directly at you.',

    'Central Hall': 'Portraits of former presidents glare with passive-aggressive energy, as though disappointed in\n'
                    'your demon-hunting résumé. The overhead lights flicker only when you move, which seems like a\n'
                    'haunting or just a poorly timed electrical bill. A faint smell of sulfur clings to the hall like\n'
                    'bad cologne. Upon further inspection of a bust of Lincoln, you find a rosary draped around it.',

    'Grand Stairway': 'Steps groan with dramatic enthusiasm as if performing for a haunted theater audience. The\n'
                      'chandelier sways gently overhead without any reasonable physics involved. A low growl drifts\n'
                      'from the upper floor, suggesting someone upstairs is rehearsing their villain reveal. The\n'
                      'door behind you slams shut revealing a tattered journal on the floor.',

    'Oval Office': 'The Resolute Desk is cluttered with half-signed documents and scratch marks that weren’t there\n'
                   'in the history textbooks. Curtains sway without the courtesy of an open window. A muted voice\n'
                   'echoes from nowhere, sounding suspiciously like someone important practicing Latin backwards.\n'
                   'Attached to the chair is a set of restraints, as if waiting for a particularly unruly visitor.',

    'Library': 'Books lie scattered across the carpet as if someone was desperately searching for forbidden\n'
               'knowledge. A single volume hovers for a moment before dropping like it got caught. A whisper threads\n'
               'between the shelves that sounds suspiciously like “shhh.”',

    'Presidential Bedroom': 'The bed is suspiciously perfect—as if made by someone who hasn’t slept in a decade—while\n'
                            'a deep metallic rattling pulses from a large trunk nearby. Suddenly, the lid blasts open\n'
                            'and Vice President Biden erupts from inside, eyes blazing and voice layered with Shax’s\n'
                            'snarling growl, demanding to know who moved his “ancient soul-relics.” He leans\n'
                            'uncomfortably close, hisses something that sounds like a curse and a tax form, then\n'
                            'threatens to “redecorate your insides” if you don’t start returning demonic property\n'
                            'immediately.',

    'Map Room': 'Historical maps cover the walls, though one seems lightly singed in regions that don’t typically\n'
                'self-ignite. Dusty tomes crowd the tables, including a conveniently placed beginner’s exorcism\n'
                'guide. A strange warmth radiates from the fireplace, despite the fire being long extinguished.\n'
                'On the mantelpiece, an ancient Bible rests.',

    'Dining Room': 'Plates are set at the long table, though all the chairs are suspiciously pulled back, like\n'
                   'invisible guests just stormed out. A gelatinous dessert wobbles on its own and should probably\n'
                   'be classified as its own supernatural threat. The air tastes faintly of burnt toast and ominous\n'
                   'dinner parties. A glass of water sits resolutely on the sideboard, untouched and unnervingly still.'
}

# Define item stories for lore purposes
item_stories = {
    'Video Camera': 'You observe the video camera carefully. It appears to be working. You feel well equipped to\n'
                    'document any supernatural occurrences you might encounter in the White House. Peeking through\n'
                    'the footage on the screen, you notice a shadowy figure lurking in the background of previous\n'
                    'recordings...',

    'Rosary': 'You delicately observe the rosary beads, its ornate crucifix gleaming under the dim light. A sense of\n'
              'calm washes over you as you hold it, as if the weight of centuries of faith is now in your hands. You\n'
              'feel prepared to face any dark forces that may come your way.',

    'Journal': 'You open the journal, its pages yellowed with age and filled with hurried, frantic handwriting. The\n'
               'entries detail a summoning ritual gone wrong, unleashing a malevolent entity within the White House.\n'
               'The last entry is a desperate plea for help, warning anyone who finds it to beware of the demon whose\n'
               'name appears all over the pages: Shax.',

    'Restraints': 'You observe the sturdy restraints, noticing symbols of protection etched into the leather. They\n'
                  'seem designed to hold something-or someone-of considerable strength. You feel a mix of apprehension\n'
                  'and readiness, knowing that these restraints might be crucial in subduing a possessed individual.',

    'Book': 'You read the book\'s title: "Beginner\'s Guide to Demonic Exorcism." Flipping through its pages, you\n'
            'find detailed instructions on identifying and expelling various demonic entities. The book also contains\n'
            'prayers and rituals that could prove invaluable in your mission to save the White House from demonic\n'
            'influence.',

    'Bible': 'You study the ancient Bible, its leather cover worn from years of use. As you flip through its pages,\n'
             'you find passages that speak of faith, protection, and the power of holy water. The words seem to\n'
             'resonate with a comforting energy, reinforcing your resolve to confront the supernatural challenges ahead.',

    'Glass Of Water': 'You observe the glass of water, its surface perfectly still and clear. As you hold it, you\n'
                      'feel a subtle warmth. Is it demonic forces or a holy presence? You can\'t be sure, but it\n'
                      'might come in handy later.'
}

# Function to display player hints
def show_hints():
    # Print available directions and room names if visited
    print("\nAvailable directions:")
    for direction in rooms[current_room]:
        if direction in ['North', 'South', 'East', 'West']:
            connected_room = rooms[current_room][direction]
            room_name = "unknown"
            if rooms[connected_room]['visited']:
                room_name = connected_room

            print(f"{direction}: {room_name}")

    # Print item if present
    if 'item' in rooms[current_room]:
        print(f"\nItem: {rooms[current_room]['item']}")

# Function to display room story
def show_room_story(room):
    if not rooms[room]['visited']:
        print("\n╔ [Story] ╗")
        print(f"{story[room]}")
        print("╚═════════╝")
        rooms[room]['visited'] = True
    else:
        print(f"\n→ You get a sense that you have been here before...")

    print(f'\n→ You are in the {room}.')

# Function to display item lore
def show_item_story(item):
    if item in item_stories:
        print("\n╔ [Item Lore] ╗")
        print(f"{item_stories[item]}")
        print("╚═════════════╝")

# Function to show instructions
def show_instructions():
    print("\n-------------------------")
    print("\nInstructions:")
    print("Type 'go [direction]' to move between rooms (North, South, East, West).")

    if "item" in rooms[current_room]:
        print("Type 'get [item]' to pick up an item.")

    print("Type 'exit' to quit the game.")

# Initialize game state
current_room = 'Lawn'
inventory = []
running = True

# Function to handle villain battle
def battle_villain():
    print("\n→ A menacing presence fills the room as Vice President Biden, possessed by the demon Shax, confronts you!")
    input("\n→ Press Enter to continue...")

    win = False

    # Check for video camera
    if 'Video Camera' in inventory:
        print("\n→ You brandish the Video Camera, its lens glowing with a mysterious light. Shax recoils, hissing in\n"
              "  fury. The camera captures his true image, weakening his hold on the Vice President.")
        input("\n→ Press Enter to continue...")
    else:
        print("\n→ Without any means to document or expose the demon, Shax lunges at you with terrifying speed.\n"
              "  In a flash, everything goes dark as he overpowers you. A video camera might have let you see\n"
              "  through his illusions...")
        return win

    # Check for journal
    if 'Journal' in inventory:
        print("\n→ You recall from the journal his name and repeat it, invoking command over the entity. \"Shax, Shax,\n"
              "  SHAX!!!\" The demon snarls, momentarily distracted by the sound of his own name.")
        input("\n→ Press Enter to continue...")
    else:
        print("\n→ You struggle to remember any details about the demon, leaving you vulnerable as Shax regains his\n"
              "  composure and strikes a lethal blow. If only you had some information about him...")
        return win

    # Check for restraints
    if 'Restraints' in inventory:
        print("\n→ Quickly, you secure the possessed Vice President with the Restraints, chanting prayers of binding.\n"
              "  Shax howls in rage as his influence wanes...")
        input("\n→ Press Enter to continue...")
    else:
        print("\n→ Lacking any means to contain the demon, Shax breaks free of your grasp and delivers a fatal attack.\n"
              "  You should have found some Restraints...")
        return win

    # Check for uncrafted Holy Water
    if 'Rosary' in inventory:
        print("\n→ You clutch the Rosary tightly, unsure if it will help. You attempt to do... something with it...\n"
              "  but nothing happens. Shax apprehends you and reaches into your very soul as the room goes dim.\n"
              "  Perhaps combining the Rosary with something else would be more effective...")
        return win

    # Check for uncrafted Holy Water
    if 'Glass Of Water' in inventory:
        print("\n→ You hold up the Glass Of Water, hoping for something miraculous. You splash it on the demon,\n"
              "  but to no effect. He laughs menacingly before striking you down. Maybe the water needed to be\n"
              "  blessed first...")
        return win

    # Check for crafted Holy Water
    if 'Holy Water' in inventory:
        print("\n→ You splash the Holy Water onto the Vice President, and Shax screams as the sacred liquid burns away\n"
              "  his demonic essence. It seems his influence is finally weakening!")
        input("\n→ Press Enter to continue...")
    else:
        print("\n→ Without Holy Water, you are unable to purify the Vice President. Shax seizes the opportunity to\n"
              "  strike a deadly blow.")
        return win

    # Check for Bible
    if 'Bible' in inventory:
        print("\n→ You read aloud a passage from the Bible, invoking divine authority. Shax writhes in agony as the\n"
              "  sacred words strip away his power...")
        input("\n→ Press Enter to continue...")
    else:
        print("\n→ Lacking any spiritual recourse, you are defenseless as Shax delivers a fatal strike to your soul.\n"
              "  A bible might have helped...")
        return win

    winning_items = ['Video Camera', 'Journal', 'Restraints', 'Holy Water', 'Bible', 'Book']

    # Check if all winning items are in inventory
    if all(item in inventory for item in winning_items):
        win = True

    # Defeat scenario
    if not win:
        print("\n→ Despite your efforts, Shax's power proves too great. With a final, devastating blow, he overcomes\n"
              "  you. If only you had guidance from the Book \"Beginner's Guide to Demonic Exorcism...\"")
        return win

    # Victory scenario
    print("\n╔ [Victory] ╗")
    print("→ With a final recitation of the exorcism rites from the Book \"Beginner's Guide to Demonic Exorcism,\"\n"
          "  Shax lets out a blood-curdling scream before dissipating into a wisp of smoke. The Vice President\n"
          "  collapses, freed from the demon's grasp. You've successfully exorcised Shax from the White House!")
    print("╚═══════════╝")

    return win

# Function to show inventory
def show_inventory():
    print("\n╔ [Inventory] ╗")
    if inventory:
        print(", ".join(inventory))
    else:
        print("Your inventory is empty.")
    print("╚═════════════╝")

# Function to move between rooms
def move_rooms(direction):
    global current_room, running

    if direction in rooms[current_room]:
        current_room = rooms[current_room][direction]
        print(f"→ You move {direction}...")
        show_room_story(current_room)
    else:
        print("→ You can't go that way.")

    if "villain" in rooms[current_room]:
        win = battle_villain()
        input("\n→ Press Enter to continue...")

        if win:
            print("\n→ Congratulations! You have defeated the demon and saved the White House!")
            global running
            running = False
        else:
            print("\n→ Game Over. The demon has prevailed.")
            running = False

# Function to get items
def get_item(item):
    if 'item' in rooms[current_room] and rooms[current_room]['item'] == item:
        inventory.append(item)
        print(f"→ You picked up the {item}.")
        show_item_story(item)
        del rooms[current_room]['item']
    else:
        print(f"→ There is no {item} here to get.")

    # Check for combo of Rosary and Glass Of Water
    if 'Rosary' in inventory and 'Glass Of Water' in inventory:
        print("\n→ Upon collecting both the Rosary and the Glass Of Water, you feel a surge of holy energy coursing\n"
              "through you. The items resonate with a divine power, the water glowing faintly as you clutch the\n"
              "Rosary. You believe you have turned the Glass Of Water into Holy Water!")

        # Craft Holy Water
        inventory.remove('Rosary')
        inventory.remove('Glass Of Water')
        inventory.append('Holy Water')

    # Show current room
    print(f"\n→ You are still in the {current_room}.")

# Command parser
def parse_command(user_command):
    global running

    # split command into parts
    user_command = user_command.lower().strip().split()

    base_command = user_command[0]

    if base_command == 'exit':
        print("→ Exiting game. Goodbye!")
        running = False

    elif base_command == 'go' and len(user_command) == 2:
        move_rooms(user_command[1].title())

    elif base_command == 'get' and len(user_command) > 1:
        get_item(" ".join(user_command[1:]).title())

    else:
        print("Invalid command. Please use 'go [direction]', 'get [item]', or 'exit'.")

    if running:
        show_inventory()
        show_hints()

def main():
    # Tell the opening narrative
    print("\n╔ [Story] ╗")
    print("The phone rings at 3:17 a.m. on a cold December night in 2009, and you assume it’s your mom asking for her\n"
          "Netflix password again—but no, it’s actually the President of the United States: Barrack Obama. He calmly\n"
          "explains that the White House has been overrun by a demon and that your weekend plans are now “urgent\n"
          "supernatural business.” Apparently the Vice President is possessed, and honestly you’re not even sure how\n"
          "to process that information before coffee. Still, you grab your coat, your courage, and a coupon for holy\n"
          "water (just in case) and head for Washington.\n\n"
          "Along the way, you stop for some supplies, but stores are closed and streets are empty. You continue onwards,\n"
          "determined to reach the President and save the country from whatever evil has taken hold...\n\n"
          "After a tense drive past barricades and armed guards, you arrive at the White House, seemingly deserted and\n"
          "void of any signs of life...")
    print("╚═════════╝")

    # Show initial room story
    show_room_story(current_room)

    # Show initial inventory and hints
    show_inventory()
    show_hints()

    # Game loop
    while running:
        show_instructions()

        # Get user input
        user_command = input("\n> ")
        print()
        parse_command(user_command)

if __name__ == "__main__":
    main()

    # Play again prompt
    while True:
        replay = input("\nWould you like to play again? (yes/no): ").strip().lower()
        if replay == 'yes':
            # Reset game state
            rooms = build_rooms()
            current_room = 'Lawn'
            inventory.clear()
            for room in rooms:
                rooms[room]['visited'] = False
            running = True
            main()
        elif replay == 'no':
            print("Thank you for playing! Goodbye!")
            break
        else:
            print("Invalid input. Please enter 'yes' or 'no'.")