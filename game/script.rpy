# script.rpy

init python:
    import subprocess
    import os    
    import textwrap


    def ai_call(user_message):
        #https://docs.python.org/3/library/os.path.html
        project_root = renpy.config.basedir
        main_path = os.path.join(project_root, "main.py")
        python_exe = os.path.join(project_root, ".venv", "Scripts", "python.exe")

        # problemi con la versione web della build, visto che non trova il main
        # ricordarsi di mettere il main nella build PC/Linux altrimenti non c'è
        if not os.path.exists(main_path):
            return f"Error: main.py not found at {main_path}"

        #https://docs.python.org/3/library/subprocess.html
        try:
            result = subprocess.run(
                [python_exe, main_path, user_message],
                capture_output=True,
                text=True,
                cwd=project_root,
                creationflags=subprocess.CREATE_NO_WINDOW
            )

            if result.returncode != 0:
                return f"Error running main.py:\n{result.stderr}"
            else:
                return result.stdout

        except Exception as ex:
            return f"Exception occurred: {str(ex)}"


define s = Character("Mysterious Statue", color="#c8a165")
define h = Character("Henry Collins", color="#334b2f")
define m = Character("Margaret Ravenscroft", color="#b29f13")
define c = Character("Clara Ravenscroft", color="#823f1f")

#https://lemmasoft.renai.us/forums/viewtopic.php?t=9185
image background = im.Scale("images/background.jpg", 1920, 1080)
image bedroom = im.Scale("images/bedroom.jpg", 1920, 1080)
image living = im.Scale("images/living.jpg", 1920, 1080)
image fire = im.Scale("images/fire.jpg", 1920, 1080)
image library = im.Scale("images/library.jpg", 1920, 1080)
image interrogation = im.Scale("images/interrogation.jpg", 1920, 1080)

image statue = im.Scale("images/statue.png", 600, 800)
image sister = im.Scale("images/sister.png", 600, 800)
image niece = im.Scale("images/niece.png", 600, 800)
image collector = im.Scale("images/collector.png", 600, 800)
image edward = im.Scale("images/edward.png", 600, 800)

define counter = 3
define collector_counter = True
define niece_counter = True
define sister_counter = True

label start:

    scene black
    with fade
    #https://www.renpy.org/doc/html/dialogue.html
    #https://www.renpy.org/doc/html/text.html
    centered "{size=60}{color=#c8a165}Ravenscroft Murder Mystery{/color}{/size}"
    pause 1.0
    centered "{size=30}{color=#ffffff}An AI Detective Story{/color}{/size}"
    pause 0.5
    centered "{size=25}{color=#ffffff}To play this game, you need to run the{/color} {color=#AAAAFF}liquid/lfm2-1.2b{/color} {color=#ffffff}AI model locally on port 1234{/color}{/size}"
    pause 0.5
    scene black with fade
    pause 1.0


    play music "audio/track.mp3" loop
    scene background with fade
    show statue at center with dissolve
    pause 1.0

    s "Welcome, detective."
    s "Thank you for coming. A crime has occurred at Ravenscroft Manor."

    show statue at left 

    show edward at right with dissolve
    s "Edward Ravenscroft, a man of wealth and taste, lies dead in his study."
    s "He was discovered shortly after a loud crash echoed through the manor."
    s "And now his prized Aztec statue has vanished. You need to discover the truth behind this murder."
    hide edward with fade

    pause 0.5

    s "Three guests were present that night:"

    show collector at right with dissolve
    s "Henry Collins, an old friend of Edward, and fellow collector of rare art."
    hide collector with fade

    show niece at right with dissolve
    s "Clara Ravenscroft, Edward’s niece, who was taking care of him since the passing of her parents."
    hide niece with fade

    show sister at right with dissolve
    s "Margaret Ravenscroft, his sister-in-law, living close to Edward since her husband's passing 5 years ago."
    hide sister with fade

    show statue at center with dissolve
    #pause 0.5

    s "Detective, you are here to uncover the truth."
    s "I hold the answers for the crime, the murderer, and the events that unfolded that night."
    s "You may ask three questions, either to me or the suspects. At the end, you have to tell me who the killer is. Choose wisely."
    
    jump menu_choice


label menu_choice:
    scene interrogation
    call hide_all_characters from _call_hide_all_characters
    if counter > 0:
        s "What is your next move, detective?"
        menu:
            "Question the statue":
                jump question_statue

            "Question Henry Collins":
                jump question_henry

            "Question Clara Ravenscroft":
                jump question_clara

            "Question Margaret Ravenscroft":
                jump question_margaret
    
    else: 
        jump murderer_scene

label question_statue: 
    call hide_all_characters from _call_hide_all_characters_1
    scene background 
    show statue at center 
    
    s "What truth do you seek from me?" 

    $ player_question = ""
    while not player_question:
        $ player_question = renpy.input("Type your question here:").strip()
        if not player_question:
            s "You must ask me something, detective."

    $ player_answer = "Answer me with 50 words max. " 
    
    s "Let me recall..."
    #pause 0.5
    
    python:
        ai_response = ai_call(player_answer + player_question)    
 
        try:
            for chunk in textwrap.wrap(ai_response, 150):
                renpy.say(s, chunk)
        except Exception as e:
            renpy.say(s, "The truth is hidden from me. I cannot help you right now.")

    s "The truth hides in plain sight, detective." 
    
    $ counter -= 1 
    jump menu_choice


label question_henry:
    call hide_all_characters from _call_hide_all_characters_2
    scene fire
    show collector at center

    if collector_counter:
        h "Detective, this is all quite dreadful. Edward was a good man."
        $ collector_counter = False

    h "If you think I can clear things up, ask away."
    
    $ player_question = ""
    while not player_question:
        $ player_question = renpy.input("Type your question here:").strip()
        if not player_question:
            h "You must ask me something, detective."
    
    $ player_answer = "My question is directed to Henry, so reply to me as if you were him with 50 words max. "

    h "Let me think for a moment."
    #pause 0.5

    python:  
        ai_response = ai_call(player_answer + player_question)    
 
        try:
            for chunk in textwrap.wrap(ai_response, 150):
                renpy.say(h, chunk)
        except Exception as e:
            renpy.say(h, "Sorry, I can't remember at the moment.")

    #h "[ai_response]"
    h "I hope that sheds some light on your investigation." 

    $ counter -= 1
    jump menu_choice

label question_clara:
    call hide_all_characters from _call_hide_all_characters_3
    scene living
    show niece at center

    if niece_counter:
        c "Oh... Detective. I still can’t believe what has happened."
        $ niece_counter = False

    c "If you must question me, please make it quick."

    $ player_question = ""
    while not player_question:
        $ player_question = renpy.input("Type your question here:").strip()
        if not player_question:
            c "Uh? You don't have anything to say?"

    $ player_answer = "My question is directed to Clara, so reply to me as if you were her with 50 words max. "

    c "Let me think, it’s all such a blur."
    #pause 0.5

    python:
        ai_response = ai_call(player_answer + player_question)    
 
        try:
            for chunk in textwrap.wrap(ai_response, 150):
                renpy.say(c, chunk)
        except Exception as e:
            renpy.say(c, "Mmmm, I wish I could remember.")

    #c "[ai_response]"
    c "That’s all I can remember for now."
    
    $ counter -= 1
    jump menu_choice

label question_margaret:
    call hide_all_characters from _call_hide_all_characters_4
    scene library
    show sister at center

    if sister_counter:
        m "Detective, I assure you, this house has seen enough grief already."
        $ sister_counter = False

    m "If you believe I can help, then ask your question."
    
    $ player_question = ""
    while not player_question:
        $ player_question = renpy.input("Type your question here:").strip()
        if not player_question:
            m "What is your question then?"

    $ player_answer = "My question is directed to Margaret, so reply to me as if you were her with 50 words max. "

    m "Oh dear, let me think for a moment."
    pause 0.5
    
    python:
        ai_response = ai_call(player_answer + player_question)    
 
        try:
            for chunk in textwrap.wrap(ai_response, 150):
                renpy.say(m, chunk)
        except Exception as e:
            renpy.say(m, "Oh detective, I cannot remember now, I'm terribly sorry.")


    #m "[ai_response]"
    m "I hope that helps you see things a bit clearer, detective."

    $ counter -= 1
    jump menu_choice


label murderer_scene:
    call hide_all_characters from _call_hide_all_characters_5
    scene background with fade
    show statue at center

    s "Enough talk, detective."
    s "You’ve had your questions."
    s "Now speak the name of the murderer, and let justice be done."

    s "Who is the murderer?"
    menu:
        "Henry Collins":
            jump arrest_henry

        "Clara Ravenscroft":
            jump arrest_clara

        "Margaret Ravenscroft":
            jump arrest_margaret

label arrest_henry:
    call hide_all_characters from _call_hide_all_characters_6
    scene fire
    show collector at center

    "You accuse Henry Collins!"
    pause 0.5
    h "What? Me? Detective, that’s absurd!"
    h "Edward was my friend. I came here to celebrate our partnership, not end it!"
    h "He was going to gift me the Aztec statue himself, why would I kill him for it?"
    pause 1.0

    hide collector
    show statue at center with dissolve
    s "You are mistaken, detective. The testament confirms Henry was to receive the statue as a gift."
    s "The true killer still walks free."
    jump game_over

label arrest_clara:
    call hide_all_characters from _call_hide_all_characters_7
    scene living
    show niece at center

    "You accuse Clara Ravenscroft!" with vpunch
    pause 0.5
    c "...!"
    c "I—I didn’t mean to... I just wanted him to listen!"
    c "He changed everything! The will, the fortune... he left ME with nothing!"
    c "After I've taken care of him for all this time, this is how he repays me."
    c "...."
    c "................"
    c "He deserved it."
    pause 1.0

    hide niece
    show statue at center with dissolve
    s "The truth hsa been discovered."
    s "When she found out her name was taken out from Edward's testament, she killed him with the Aztec statue in his studio."
    s "You were right, detective."
    jump game_win

label arrest_margaret:
    call hide_all_characters from _call_hide_all_characters_8
    scene library
    show sister at center

    "You accuse Margaret Ravenscroft!"
    pause 0.5
    m "Me? Good heavens, no!"
    m "Edward was my husband's brother, and I loved him."
    m "I would never do him any harm!"
    pause 1.0

    hide sister
    show statue at center with dissolve
    s "You are mistaken, detective. She was dependant on Edward's monthly allowance to live."
    s "The true killer still walks free."
    jump game_over

label game_over:
    scene black with fade
    s "Justice eludes your grasp."
    s "Perhaps next time, you’ll manage to get the killer."
    return

label game_win:
    scene black with fade
    s "With the murderer unmasked, the manor breathes again."
    s "The Aztec statue falls silent, its purpose has been fulfilled."
    return


label hide_all_characters:
    hide statue
    hide collector
    hide niece
    hide sister

    with dissolve
    return
#python:       ai_response = ai_call()    e "[ai_response]"