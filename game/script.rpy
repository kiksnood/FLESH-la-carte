# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define b = Character("Bonnie")

image bonny namebox = "images/UX_UI/NAMECARDS/BONNIE_NAMECARD.png"
image bonny concerned = "images/BONNIE/BONNIE_CONCERNED.png"


# The game starts here.

label start:

    scene screen_hd

    show bonny concerned onlayer bonnie:
        xpos(-80)

    show bonny namebox onlayer namebox:
        pos(-180, -110)

    b "I don't.. know-Okay look, this older guy, rings, got some gray strands.. he never told me his name, but he needed a waitress. As stated in the.. paper."


    b "Once you add a story, pictures, and music, you can release it to the world!"

    return
