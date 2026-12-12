# The first two imports are for classic mode, and should not impact normal gameplay
#Lines 3,4, and 7 can be commented out or removed to run without PYGame, but classic mode will not work.
import os
import pygame
import random

os.chdir(os.path.dirname(os.path.abspath(__file__)))

EMACHINE_BOOT_TIME = 6.7 #minutes, how long it takes for the eMachines eOne in the manager's office to boot up
TOTAL_MEMES = 10 #total number of memes in the game, used to determine if the player has collected all of them
INTERNET_MEMES_LOWER = 1 #lower bound for random.randint when selecting a meme from the internet
INTERNET_MEMES_UPPER = 5 #upper bound for random.randint when selecting a meme from the internet
FILE_MEMES_LOWER = 5 #lower bound for random.randint when selecting a meme from the manager's computer
FILE_MEMES_UPPER = 9 #upper bound for random.randint when selecting a meme from the manager's computer
EVIDENCE_REQUIRED_TO_MGR = 4 #number of pieces of evidence required to confront the manager

def classic_mode():
    pygame.init()                                      # Start PyGame so we can use it
    screen = pygame.display.set_mode((800, 1000))       # Create a 800 by 1000 pixel window
    pygame.display.set_caption("Pioneer Burger King Foot Lettuce Clicker - Play the original at https://scratch.mit.edu/projects/894921586/")      # Text shown in the window's title bar
    font = pygame.font.Font(None, 48)                  # Default font, size 48, used for drawing text
    clock = pygame.time.Clock()                        # Controls how fast the game loop runs

    #load my amazing music
    pygame.mixer.music.load("music.wav")
    pygame.mixer.music.set_volume(0.5)
    pygame.mixer.music.play(-1)  # Play the music in a loop (-1 means loop forever)

    # Load the two images the game needs.
    click_img = pygame.image.load("lettuce.png")
    logo_img = pygame.image.load("Store.png")

    # A "rect" is a rectangle that holds the position and size of an image.
    # We use rects to know where to draw images and to detect mouse clicks.
    click_rect = click_img.get_rect(topleft=(150, 30))   # lettuce sits near the top of the window
    logo_rect = logo_img.get_rect(topleft=(180, 740))    # Logo sits below the text

    # === GAME VARIABLES ===
    score = 0     # How many points the player has earned
    ppc = 1       # Points Per Click, how much each click of Pete is worth
    cost = 100    # How much the next upgrade costs

    # === MAIN GAME LOOP ===
    # This loop runs over and over until the player closes the window.
    # Each pass through the loop is called a "frame".
    running = True
    while running:

        # --- Handle events (clicks, keys, closing the window) ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False                        # Player clicked the X to close the window

            if event.type == pygame.MOUSEBUTTONDOWN:
                # Did the player click on the lettuce?
                # collidepoint checks if the mouse position is inside the rect.
                if click_rect.collidepoint(event.pos):
                    score = score + ppc                # Reward the player with ppc points

                # Did the player click on the logo AND have enough score to afford it?
                if logo_rect.collidepoint(event.pos) and score >= cost:
                    score = score - cost               # Pay the cost
                    ppc = ppc + 1                      # Each click is now worth one more point
                    cost = int(cost * 1.5)             # Next upgrade costs 50 percent more

        # --- Draw everything to the screen ---
        # Always fill the background first, otherwise old frames stay visible.
        screen.fill((255, 255, 255))                   # White background. Colors are (Red, Green, Blue).

        # blit means "paste this image onto the screen at this position".
        screen.blit(click_img, click_rect)

        # font.render turns a string into a text image. Then we blit it onto the screen.
        # The True means "smooth the edges". (0, 0, 0) is black.
        screen.blit(font.render(f"Score: {score}", True, (0, 0, 0)), (200, 560))
        screen.blit(font.render(f"PPC: {ppc}", True, (0, 0, 0)), (200, 610))
        screen.blit(font.render(f"Upgrade: {cost}", True, (0, 0, 0)), (200, 660))

        # Only show the logo (the upgrade button) when the player can afford it.
        if score >= cost:
            screen.blit(logo_img, logo_rect)

        # Tell PyGame to actually show everything we just drew this frame.
        pygame.display.flip()

        # Wait so the loop runs at most 60 frames per second.
        # Without this, the game runs as fast as your computer allows and uses 100% of a CPU core.
        clock.tick(60)

    # When the loop ends, shut PyGame down cleanly.
    pygame.quit()

def start_game():
    print() #clean line
    print("THE DATE IS JULY 15, 2012")
    print("THE LOCATION IS 41.5204058° N, 81.4542380° W")    
    print("YOU ARE AN EMPLOYEE AT THE BURGER KING IN MAYFIELD HEIGHTS, OHIO")
    print("""
+-----------------------------------+
|                                   |
|          BURGER KING              |
|                                   |
+-----------------------------------+""")
    print("YOU ARE IN THE KITCHEN, AND YOU NOTICE SOMETHING STRANGE")
    print("YOUR MISSION: INVESTIGATE THE SUSPICIOUS LETTUCE")

    evidence = []
    inventory = []
    memes = []    
    game_over = False

    while game_over == False: #MAIN GAME LOOP
        # GAME MENU
        print()
        print("CHOOSE A LOCATION TO INVESTIGATE:")
        print()
        print("1. Kitchen")
        print("2. Freezer")
        print("3. Storage Room")
        print("4. Manager's Office")
        print("0. Quit to MAIN MENU (PROGRESS WILL BE LOST!)")
        selection = input("Select an option: ")
        if selection == "1":
            print() #blank line
            ascii_art(2) #kitchen ascii art
            print() #blank line
            print("You enter the kitchen. You notice a suspicious smell and a bin of lettuce sitting in the corner...")
            print("What do you do?")
            print() #blank line
            print("1. Inspect the lettuce")
            print("2. Inspect the floor")
            print("3. Ask your coworkers about suspicious activity")
            print("Any other key: Leave the kitchen")            
            kitchen_selection = input("Select an option: ")
            if kitchen_selection == "1":
                print() #blank line
                print("You inspect the lettuce and notice that it has a strange smell and some signs of possible fungus.")
                print("You find a mysterious note attached to the lettuce that reads: 'REMEMBER: 1 in 6 PEOPLE WASH THEIR HANDS'.")
                if "Lettuce Evidence" not in evidence:
                    evidence.append("Lettuce Evidence")
            elif kitchen_selection == "2":
                print() #blank line
                print("You inspect the floor and notice some suspicious shoe prints leading to the storage room.")
                if "Shoe Print" not in evidence:
                    evidence.append("Shoe Print")
            elif kitchen_selection == "3":
                print() #blank line
                print("You ask your coworkers about suspicious activity, but he nervously looks around before answering.")
                print("'I saw something... but I never saw nothing'. He refuses to say anything else.")        
            else:
                print() #blank line
                print("You leave the kitchen.")

        elif selection == "2":
            print() #blank line
            ascii_art(3) #freezer ascii art
            print() #blank line
            print("You enter the freezer. You hear something moving.")
            if "Lettuce Evidence" in evidence:
                print("You find a second container of suspicious lettuce.")
                print("There is a note that reads: 'THE TRUTH IS OUT' attached to it.")
                if "Freezer Note" not in evidence:
                    evidence.append("Freezer Note")
            else:
                print("You find nothing particularly suspicious. Maybe check the kitchen first.")

        elif selection == "3":
            print() #blank line
            ascii_art(4) #storage room ascii art
            print() #blank line
            print("You enter the storage room. There are boxes everywhere.")
            if "Shoe Print" in evidence:
                print("You notice shoe prints on the floor.")
                print("They lead to a box containing Suspicious shoes.")
                if "Suspicious Shoes" not in inventory:
                    inventory.append("Suspicious Shoes")
                    print("You take the shoes and put them in your inventory.")
            else:
                print("You hear strange noises from behind the boxes.")
                print("You should investigate the floor in the kitchen.")

        elif selection == "4":
            print() #blank line
            ascii_art(5) #manager's office ascii art
            print() #blank line
            print("You enter the manager's office. The manager is not inside.")
            print("You notice an eMachines eOne computer and an old TV on the desk.")
            print("What do you do?")
            print() #blank line
            print("1. Search the computer for evidence")
            print("2. Search the desk for evidence")
            print("3. Search the TV for evidence")
            print("Any other key: Leave the office")
            off_selection = input("Select an option: ")
            if off_selection == "1":
                print() #blank line
                print(f"You turn on the computer. After waiting approximately {EMACHINE_BOOT_TIME} minutes for it to boot, you find it has no password.")
                print("What do you search first?")
                print("1. Get on the internet")
                print("2. Search the boss's email")
                print("3. Search the boss's desktop for files")
                print("Any other key: Leave the computer")
                pc_selection = input("Select an option: ")
                if pc_selection == "1":
                    print() #blank line
                    print("You launch Internet Explorer and YouTube opens. A meme starts playing")
                    meme = select_meme(0)
                    if meme == 1:
                        print("NEVER GONNA GIVE YOU UP, NEVER GONNA LET YOU DOWN, NEVER GONNA RUN AROUND AND DESERT YOU")
                        if "Rick Roll" not in memes:
                            memes.append("Rick Roll")
                    elif meme == 2:
                        print("I'M IN ME MUM'S CAR, VROOM VROOM")
                        if "Vine" not in memes:
                            memes.append("Vine")       
                    elif meme == 3:
                        print("You see a video of a cat flying through space with a rainbow trail. You realize this is the famous Nyan Cat meme.")
                        if "Nyan Cat" not in memes:
                            memes.append("Nyan Cat")        
                    elif meme == 4:
                        print("You see a video of a man agressively dancing to Drogostea Din Tei by O-Zone. You realize this is the famous Numa Numa meme.") 
                        if "Numa Numa" not in memes:
                            memes.append("Numa Numa")
                    elif meme == 5:
                        print("Internet Explorer crashes immediately.")
                        if "Internet Explorer" not in memes:
                            memes.append("Internet Explorer")  
                elif pc_selection == "2":
                    print() #blank line
                    print("You find an email from the boss to a mysterious person named 'Lettuce'.")
                    print("The email reads: 'I have the lettuce. I will be at the Burger King in Mayfield Heights, Ohio on July 15, 2012 at 3:00 PM. Bring the money.'")
                    if "Email from Boss" not in evidence:
                        evidence.append("Email from Boss")
                elif pc_selection == "3":
                    print() #blank line
                    print("You find a folder on the desktop called 'HIGHLY IMPORTANT DOCUMENTS'. You open it and find a meme.")
                    meme = select_meme(1)
                    if meme == 5:
                        print("The entire computer crashes and you see the infamous Blue Screen of Death.") 
                        if "Blue Screen of Death" not in memes:
                            memes.append("Blue Screen of Death")
                    elif meme == 6:
                        print("You find a photo of the infamous Trollface meme.")
                        if "Trollface" not in memes:
                            memes.append("Trollface")
                    elif meme == 7:
                        print("You find a photo of a Shiba Inu dog with a funny expression. You realize this is the famous Doge meme.")
                        if "Doge" not in memes:
                            memes.append("Doge")
                    elif meme == 8:
                        print("You find a photo of an old man holding a coffee mug with a painful expression. You realize this is the famous Hide the Pain Harold meme.")
                        if "Hide the Pain Harold" not in memes:
                            memes.append("Hide the Pain Harold")
                    elif meme == 9:
                        print("You find a photo of a girl looking at the camera as a house is burning behind her with the caption 'ME WHEN THE LETTUCE RUNS OUT'. You realize this is the famous Disaster Girl meme.")
                        if "Disaster Girl" not in memes:
                            memes.append("Disaster Girl")
                else:
                    print() #blank line
                    print("You leave the computer.")

            elif off_selection == "2":
                print() #blank line
                print("You find an employee report that mentions a suspicious lettuce incident. It also seems to use the number 4 a whole lot.")
                if "Employee Report" not in evidence:
                    evidence.append("Employee Report")
            elif off_selection == "3":
                print() #blank line
                print("You find that the TV is tuned to CHAN. 4, but nothing else of interest. You leave the office.")
            else:
                print() #blank line                
                print("You leave the office.")

        elif selection == "0":
            game_over = True
        else:
            print("Invalid selection. Please try again.")
            print()
        print("Evidence collected:", evidence)
        print("Inventory:", inventory)
        print("Memes:", memes)
        if len(memes) == TOTAL_MEMES:
            print("You have collected all the memes! Congratulations!")
        if "Lettuce Evidence" in evidence and "Shoe Print" in evidence:
            print("You're beginning to piece together the mystery of the suspicious lettuce. Keep investigating!")      
        if len(evidence) >= EVIDENCE_REQUIRED_TO_MGR and "Suspicious Shoes" in inventory:
            print("You have collected enough evidence to confront the manager about the suspicious lettuce incident.")
            print("What do you do?")
            print() #blank line
            print("1. Confront your manager")
            print("Any other key: Keep investigating")
            mgr_selection = input("Select an option: ")
            if mgr_selection == "1":
                print() #blank line
                print("You confront your manager about the suspicious lettuce incident.")
                if "Freezer Note" in evidence and "Employee Report" in evidence:
                    print("He looks nervous and tries to deny everything, but you present the evidence you have collected.")
                    print("'You weren't supposed to find that...'")
                    print("YOU FOUND THE FOOT LETTUCE CONSPIRACY!")
                    print("Congratulations! You have solved the mystery of the suspicious lettuce!")
                    ascii_art(1) #winning ascii art
                    game_over = True
                else:
                    print() #blank line
                    print("'I don't know what you're talking about...'")
                    print("He laughs and sends you back to work.")
                    print("You need more evidence!")
            else:
                print() #blank line
                print("You decide to keep investigating")    

    main()  # Return to main menu on exit or game over

def select_meme(website): #randomly selects a meme when searching the manager's computer with randint, if website is zero, it selects between youtube memes
    if website == 0:
        meme = random.randint(INTERNET_MEMES_LOWER, INTERNET_MEMES_UPPER)
    else:
        meme = random.randint(FILE_MEMES_LOWER, FILE_MEMES_UPPER)
    return meme

def ascii_art(scene): #generates ascii art when called
    if scene == 1: #Winning
        print(r"""
              ___________
             '._==_==_=_.'
             .-\:      /-.
            | (|:.     |) |
             '-|:.     |-'
               \::.    /
                '::. .'
                  ) (
                _.' '._
               `"""""""`

       You're Winner! Conglaturation!
(Yes, this is in fact two more meme references :D)
    """)
    elif scene == 2: #kitchen ascii art
        print(r"""
     BURGER KING  -  KITCHEN
  ================================
  |  F L A M E   B R O I L E |
  |  [======================] |
  |     __   __   __   __     |
  |    |==| |==| |==| |==|    |
  |    |__| |__| |__| |__|    |
  |       \  /    \  /         |
  |        \/      \/          |
  |                             |
  |  [sink]    [prep]   [fryer]|
  |   ____      ______   (___) |
  |  |____|    |      |  |___| |
  |                             |
  |  Lettuce bin                |
  |  /=============\            |
  | |   ~  ~  ~  ~  |           |
  | | ~  ~  ~  ~   ~|           |
  | | ~  ~  ~  ~  ~ |           |
  | |_______________|           |
  |                             |
  ================================
    """) 
    elif scene == 3: #freezer ascii art
        print(r"""
     ____________________________________
    /                                    /|
   /       COMMERCIAL WALK-IN FREEZER   / |
  /____________________________________/  |
  |  F   R   E   E   Z   E   R        |  |
  |====================================|  |
  ||  [Shelf]   [Shelf]   [Shelf]     ||  |
  ||  [ box ]   [ box ]   [ case ]    ||  |
  ||  [====]    [====]    [====]      ||  |
  ||                                  ||  |
  ||  [ tray ]  [ tray ]  [ crate ]   ||  |
  ||  [====]    [====]    [====]      ||  |
  ||                                  ||  |
  ||       /================\        ||  |
  ||      /  \  \  \  \  \  \        ||  |
  ||     |    COLD STORAGE            ||  |
  ||      \  /  /  /  /  /  /        ||  |
  |====================================|  |
  |  O  |  [ -18 C ]  |  H            | /
  |_____|___________|____|_____________|/
              |||||||||
            """)     
    elif scene == 4: #storage room ascii art
        print(r"""
          STORAGE ROOM
  ================================
  ||  |//////////////////////|  ||
  ||  |                     |  ||
  ||  |====================|  ||
  ||  | [#####] [#####]    |  ||
  ||  |  |___|   |___|     |  ||
  ||  | [ box ] [ box ]    |  ||
  ||  |  |___|   |___|     |  ||
  ||  |====================|  ||
  ||  | [_____] [_____]    |  ||
  ||  | |     | |     |    |  ||
  ||  | | BOX | | BOX |    |  ||
  ||  | |_____| |_____|    |  ||
  ||========================|  ||
  ||  ____  ____  ____     |  ||
  || |    ||    ||    |    |  ||
  || | BOX|| BOX|| BOX|    |  ||
  || |____||____||____|    |  ||
  ||  ____  __________     |  ||
  || |    ||          |    |  ||
  || | BOX||  LARGE   |    |  ||
  || |____||  BOX     |    |  ||
  ||       |__________|    |  ||
  ================================
            """)      
    elif scene == 5: #manager's office ascii art
        print(r"""
          __________________
         /                  \
        /                    \
       |   _________________ |
       |  |                 | |
       |  |                 | |
       |  |                 | |
       |  |_________________| |
       |______________________|
         /  |            |  \
        /___|            |___\
             \__________/

        ====================

              
             .-----------.
            /            \
           |  __________  |
           | |          | |
           | | [  ][ ]  | |
           | |__________| |
           |eMachines eOne|
           |______________|
           | [POWER] [ ) ]|
           '=============='
                 ||
        ______________________
       /                      \
      |      /  \  /  \       |
      |=====|____||____|======|
      |                      |
      |======================|
      |      |          |      |
      |      |          |      |
      |______|          |______|
              DESK          
            """)
def main(): 
# MAIN MENU
    print()
    print("THE FOOT LETTUCE FILES")
    print("MAIN MENU")
    print()
    print("1. Start Game")
    print("2. CLASSIC MODE :D")
    print("0. Quit")
    selection = input("Select an option: ")
    if selection == "1":
        start_game()
    elif selection == "2":
        classic_mode()
    elif selection == "0":
        print("Thanks for playing!")
        exit()
    else:
        print("Invalid selection. Please try again.")
        print()
        main()  # Restart the menu if the input is invalid

if __name__ == '__main__': 
    main()