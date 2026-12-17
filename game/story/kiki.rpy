## Kiki Moreira, 25. Streamer (kikiboom), pastel, loud, warm, sharper than she lets on, and a grown woman who
## will mention her mortgage. Food court (until 20:00) → café, live on stream (19:00–21:30) → sleep pod 09
## (from 20:30). Being on her stream is how Klara's little sister finds you.

label kiki_1:
    sd "The claw machine in the corner of the food court, pink and glowing. She's pressed against the glass with both hands, watching the claw drop, close on a pink axolotl plush, lift it, and let it go."
    ki_q "NO. No no no no. You had it. You HAD it."
    sd "She feeds it another two euros. Her phone is on a little tripod on the machine, filming nothing in particular."
    ki_q "Don't look at me like that. I know it's rigged. I'm twenty-five, I have a mortgage and an accountant, and I am allowed to waste thirty-eight euros on a claw machine on New Year's Eve."
    p "Thirty-eight?"
    ki_q "Forty now. Shh. I'm concentrating."
    sd "The claw drops. It brushes the axolotl's head affectionately and comes back up empty."
    ki_q "I hate him. His name is Señor Bubbles and I hate him."
    menu:
        "\"Let me try.\" (10 min)":
            sd "He takes the joystick. First go: nothing. Second go: nothing, and she makes a noise like a kettle. Third go, he lines it up along the tail instead of the head."
            sd "The claw closes. Señor Bubbles rises, swings, and drops down the chute."
            ki_q "SHUT UP. Shut UP. You did it. You absolute— chat, chat, a stranger just won me Señor Bubbles, I'm going to marry him."
            p "Me or the axolotl?"
            ki_q "Undecided."
            $ point("kiki")
            $ spend(10)
        "\"You know these are rigged to pay out once every few hundred goes?\"":
            ki_q "Yes! I know! That's the whole point! It's gambling for people who like plushies!"
            ki_q "...Okay that came out sad."
        "\"Aren't you a bit old for stuffed animals?\"":
            ki_q "Aren't you a bit old to be rude to strangers in food courts?"
            sd "She turns back to the machine. The conversation is over."
            $ mistake("kiki")

    ki "I'm Kiki. Kiki Moreira. Kikiboom, if you're terminally online."
    call show_profile("kiki")
    ki "I'm hosting the New Year's panel at Pop Con in Lisbon. At ten. In a costume that took me four months. Which is currently in a suitcase in the hold of a plane in Frankfurt, so, that's going great."
    ki "You've got boyfriend energy, you know. Like, a guy who has a girlfriend and is being very normal about it."
    menu:
        "\"I do. She's in Lisbon.\"":
            $ flags.add("kiki_knows")
            ki "Oh. Okay. Thanks for saying it. Most guys wait till they've already, like, bought me a drink."
            ki "That's, um. Noted. I'm noting it."
        "\"Single. Very, very single.\"":
            $ flags.add("kiki_lied")
            ki "Huh. My boyfriend-energy radar is usually so good. It's broken. Señor Bubbles broke it."
            $ point("kiki")

    ki "I'm going live from the café at seven. 'Stuck at the airport on New Year's,' very relatable content. You could be my mysterious stranger cameo."
    ki "You don't have to. Unless you want to. I'm just saying the café is a place that exists."
    $ set_stage("kiki", 1)
    return


label kiki_2:
    scene bg_cafe with dissolve
    $ play_theme("kiki")
    sd "Café Bean There. Kiki has taken over a corner table with a ring light the size of a dinner plate and Señor Bubbles propped against the sugar."
    ki "Chat, chat, CHAT. This is him. The guy. The Señor Bubbles guy."
    chat "WHO IS HE 👀 / kiki has a husband now / he looks like he sells something to dentists"
    th "How."
    ki "We're playing Would You Rather. Airport edition. Ready?"
    ki "Would you rather sleep at the gate in a puddle of someone else's coffee, or in a sleep pod with a stranger who snores?"
    menu:
        "Stay in frame and play along":
            $ flags.add("on_stream")
            p "The pod. Depends on the stranger."
            ki "Ooooh. Chat, he said it depends on the stranger."
            chat "KISS / this is better than the ball drop / 🥐🥐🥐"
            $ point("kiki")
        "Lean out of the camera's view and answer from off-screen":
            p "The pod. Depends on the stranger."
            ki "He's shy, chat. Camera-shy. It's hot actually, don't tell him."
            chat "shy king / show him!! / kiki is blushing"
        "Grab her phone and pull a face into the lens":
            $ flags.add("on_stream")
            sd "He leans in, cheek to cheek with her, and crosses his eyes at three thousand people."
            ki "OH MY GOD. Chat, he's feral. I love him."
            chat "FERAL / kiki and the dentist guy 💍 / clip it CLIP IT"
            $ point("kiki")

    ki "Okay chat, I'm going to go be a normal person for twenty minutes. Drink water. Love you. Bye bye bye."
    sd "The ring light goes off. Without it the corner is suddenly small and warm, and she's suddenly a little bit shy."
    ki "Sorry. I get loud on camera. It's like a costume."
    p "I liked the costume."
    ki "Yeah? What about when it's off?"
    if "kiki_knows" in flags:
        ki "I know you've got someone. I'm a grown-up. I'm not asking you to explain anything to me. I'm asking if you want to kiss me."
    menu:
        "\"Yes. Can I?\"":
            ki "You can. You really can."
            $ point("kiki")
        "Kiss her":
            sd "She meets him halfway before he gets there."
        "\"Your followers are going to clip this, aren't they?\"":
            ki "Ring light's off. Phone's face down. This is just us."
            ki "...But you're right to ask. Okay. Now kiss me."

    cg "The back booth. Her hands on either side of his face, her sunglasses pushed up into her hair. She kisses like she laughs: all at once, and then again."
    cg "Her cheek against his, the glitter on her face rubbing off onto his jaw, his jacket, his collar. She giggles into his mouth and doesn't stop kissing him."
    sd "She pulls back and looks at him, then bursts out laughing."
    ki "Oh no. You're sparkly. You're SO sparkly. That's not coming off. That's eco glitter, it's biodegradable, it's also forever."
    $ mark("glitter")
    ki "So. I booked a sleep pod. Pod 09, from half past eight, because I wanted a nap. It has a door that locks."
    ki "That's information. Just information. Do with it what you want."
    $ set_stage("kiki", 2)
    return


label kiki_3:
    scene bg_nap_pods with dissolve
    sd "Pod 09. A plastic capsule the colour of a lilac lollipop, a mattress, a fold-down shelf with Señor Bubbles on it, and Kiki, already inside, cross-legged in her socks."
    ki "Get in, it's freezing out there. Mind your head. MIND YOUR— okay. Okay. Are you alive?"
    p "That's the third time I've hit my head today."
    ki "Third? Who else made you hit your head?"
    sd "The pod door slides shut. A little screen above the door says 38:00 and starts counting down."

    if "kiki_lied" in flags:
        play sound "audio/sfx/buzz.ogg"
        sd "His phone lights up on the mattress between them. KLARA ❤: where are you?? 💛"
        ki "...Who's Klara with a heart?"
        menu:
            "\"My girlfriend. I lied to you at the claw machine. I'm sorry.\"":
                $ flags.discard("kiki_lied")
                $ flags.add("kiki_knows")
                sd "She's quiet for a long time. The timer says 36:41."
                ki "That sucks. That really sucks, actually."
                ki "I'm a grown woman. I still want this. I just want you to know that I hate that you lied, and I'm choosing this anyway, and that's mine, not yours."
                p "Okay."
                ki "Okay."
            "\"My sister.\"":
                ki "Your sister signs off with a yellow heart."
                ki "Get out of my pod."
                $ mistake("kiki")
                $ mistake("kiki")
                sd "He gets out of her pod. He hits his head on the way."
                return
    elif "kiki_knows" in flags:
        play sound "audio/sfx/buzz.ogg"
        sd "His phone lights up on the mattress between them. KLARA ❤: where are you?? 💛"
        ki "Turn it over. Tonight she's your problem, not mine."
        sd "He turns it over."

    ki "I want to. Like, really. Do you? Say it properly. I'm a 'say it properly' girl."
    menu:
        "\"I want to. I've wanted to since Señor Bubbles.\"":
            ki "Oh my god. That's the most romantic thing anyone's ever said to me and it's about an axolotl."
            $ point("kiki")
        "\"Yes. I want to.\"":
            ki "Good. Me too."
    ki "If I say pineapple, we stop. Pineapple's my word."
    p "Why pineapple?"
    ki "Because nobody's ever said it by accident in bed. Think about it."
    call klara_interrupt("kiki")

    cg "The purple light. Her hair coming loose from the buns one pin at a time; she drops each pin on the shelf next to Señor Bubbles, who watches, betrayed."
    cg "The pod is too small for anything to be graceful. They laugh the whole time: when his elbow hits the ceiling, when her sock gets caught, when the timer beeps a warning at 10:00 and she says \"oh, shut UP\" to it."
    cg "Then they stop laughing. Her hand flat on the curved wall, her breath fogging the plastic, her voice in his ear, saying his name like a question she already knows the answer to."
    cg "After. Tangled on a mattress built for one, glitter on everything, the timer at 00:47. She takes a photo of their two hands, fingers laced, nothing else. \"For me. Not for chat.\""

    ki "Happy almost New Year."
    p "Happy almost New Year, Kiki."
    ki "You still have glitter on your face. I'm not going to tell you where else."
    $ mark("glitter")
    $ set_stage("kiki", 3)
    return


label kiki_chat_0:
    sd "Kiki, at the gate, filming herself eating a sad sandwich for her followers. She waves at him the way you wave at someone from school."
    ki "Hiii. Stuck in the same airport, huh? Small world. Big delay."
    return

label kiki_chat_1:
    if here == "food_court":
        sd "Kiki, still at the claw machine, now trying to win Señor Bubbles a friend."
        ki "Café. Seven. Mysterious stranger cameo. I'm practising your intro. 'He came from nowhere. He sells something. Possibly to dentists.'"
    else:
        ki "Hiii. You keep finding me. Chat's going to think it's fate."
    return

label kiki_chat_2:
    if here == "cafe":
        sd "Kiki, back on stream, reading comments out loud."
        ki "Chat says hi. Chat also says, quote, 'pod 09 at half eight, don't be late, dentist man.' I didn't tell them that. I definitely didn't."
    else:
        ki "You're still sparkly. I can see you from across the terminal. You're like a lighthouse."
    return

label kiki_chat_3:
    sd "Kiki, at the gate, hair back up in buns that are not quite as neat as before, Señor Bubbles in her lap."
    ki "Don't look at me like that, I'll start giggling, and then everyone will know, and then I'll have to make a video about it."
    return

label kiki_closed:
    sd "Kiki sees him and becomes extremely interested in her phone."
    ki "No thank you."
    $ spend(5)
    return

label kiki_not_tonight:
    ki "Hey. I had fun. I just don't think I want to, um, do the pod thing. With you. No offence."
    ki "Some offence. A little."
    return

label stay_kiki:
    scene bg_nap_pods with fade
    play sound "audio/sfx/ping.ogg"
    pa "This is the final call for AW 318 to Lisbon. Gate B12 is now closing."
    ki "Was that our plane?"
    p "That was our plane."
    ki "My panel. My costume. My four months."
    ki "...Okay this is actually kind of the best content I've ever had."
    $ clock = 24 * 60
    sd "At five to midnight she goes live from pod 09, just her face in the purple light and his hand in the corner of the frame. Thirty thousand people count down with them from ten."
    chat "10 / 9 / 8 / WHO IS THE HAND / 3 / 2 / 1 / HAPPY NEW YEAR KIKI 🎆🎆🎆"
    ki "Happy New Year, chat. Happy New Year, hand."
    play sound "audio/sfx/ringtone.ogg"
    th "My phone. Klara, at midnight, from a rooftop in Lisbon."
    menu:
        "Answer, and tell her the truth.":
            stop sound
            kl "Happy New Year! Wait. Marta is screaming. Marta says you're on kikiboom's stream. In a POD. Is that your HAND?"
            p "Em. I'm not on the plane. I have to tell you something. A lot of somethings."
            sd "He tells her. Kiki turns the stream off without being asked."
            kl "I was going to ask you to move to Lisbon. Happy New Year."
            sd "She hangs up."
            $ unlock_ending("clean_break")
        "Let it ring.":
            sd "It rings under the pillow. Kiki looks at it, then at him, then turns the stream off."
            ki "You're going to have to deal with that."
            p "Next year."
            ki "It IS next year."
            stop sound
    $ unlock_ending("stay_kiki")
    jump game_end
