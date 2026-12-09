
define e = Character("Eileen")
define p = Character("Player")

label start:

    scene bg room

    show eileen happy

    e "Hey! Welcome to my world."

    p "Hello! Tum kaun ho?"

    e "Mera naam Eileen hai."

    e "Kya hum friends ban sakte hain?"

    menu:
        "Yes, let's be friends!":
            e "Yay! Ab hum best friends hain!"

        "Maybe later.":
            e "That's okay. Main wait karungi."

    return
    
