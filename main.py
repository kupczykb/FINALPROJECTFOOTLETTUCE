# Both of these imports are for classic mode, and should not impact normal gameplay
import os
import pygame

os.chdir(os.path.dirname(os.path.abspath(__file__)))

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
    click_rect = click_img.get_rect(topleft=(150, 30))   # Pete sits near the top of the window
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
                # Did the player click on Pete?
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
    print("NOT IMPLEMENTED YET COME BACK LATER")
    main()
1
def main(): 
# MAIN MENU
    print()
    print("THIS GAME HAS NOT BEEN NAMED YET, REPLACE THIS LATER")
    print("MAIN MENU")
    print()
    print("1. Start Game")
    print("2. CLASSIC MODE :D")
    print("3. Quit")
    selection = input("Select an option: ")
    if selection == "1":
        start_game()
    elif selection == "2":
        classic_mode()
    elif selection == "3":
        print("Thanks for playing!")
        exit()
    else:
        print("Invalid selection. Please try again.")
        print()
        main()  # Restart the menu if the input is invalid

if __name__ == '__main__': 
    main()