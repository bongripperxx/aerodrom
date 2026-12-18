## 31 December, 17:38, gate B12. The delay, the three women, Klara's first message, Ema (story/ema.rpy), the map.

label intro:
    call title_card("LAYOVER", _("31 December · six hours to midnight"))
    scene bg_gate_b12 with fade
    $ play_place("gate_b12")
    $ place_caption(_("Gate B12 · Terminal 2"))

    sd "The departures board above the desk. Every line is green except one."
    th "AW 318 to Lisbon. Departs 17:40. It's 17:38, and nobody is boarding."
    th "My name is [player_name]. I'm twenty-nine, I sell scheduling software to dentists, and I'm a good boyfriend in every way you can see from the outside."
    menu:
        "Look at the board again":
            th "AW 318 still says ON TIME, in the calm voice of a liar."
        "Look at the other passengers":
            th "Three hundred people pretending they aren't all watching the same desk."

    sd "His phone lights up. The lock screen: a woman with dark hair in a sunflower dress, laughing at whoever is holding the camera."
    phone "{b}Klara ❤{/b}\nBoarding soon?? Champagne is in the fridge. I have a question for you at midnight 😘"
    menu:
        th "A question. At midnight."
        "Look at the lock screen a little longer":
            th "Klara. My girlfriend of four years. The best person I know, by a distance I try not to measure."
        "Guess the question":
            th "It's either \"do you want to move here\" or \"who is Dentist.\" I'd like it to be the first one."
            th "Klara. My girlfriend of four years. The best person I know, by a distance I try not to measure."
        "Put the phone face down":
            th "Face down. As if she can see through it. As if she'd need to."
            th "Klara. My girlfriend of four years. The best person I know, by a distance I try not to measure."
    call show_profile("klara")
    th "Fourteen months ago she got the job in Lisbon, and we said long distance would be easy. For her it has been. For me it's been... a very full calendar."
    phone "{b}Dentist 🦷{/b}\nHappy NYE handsome. Shame you're away 😈"
    menu:
        th "\"Dentist\" is Petra. \"Gym Mark\" is Nina. I'm not proud of the system. I'm a little proud of the system."
        "Delete it":
            sd "He deletes the message. His thumb hovers over Klara's."
        "Delete the whole chat, to be safe":
            sd "He deletes the chat, then the photos, then checks the bin. His thumb hovers over Klara's."
            th "A clean phone. The cleanest thing about me."
        "Rename her \"Dentist (cancelled)\"":
            sd "He renames the contact, admires it, and then deletes the message anyway. His thumb hovers over Klara's."
            th "Growth. Small, but it's there."

    play sound "audio/sfx/ping.ogg"
    sd "The board flips. AW 318 · DELAYED · 23:40."
    pa "Ladies and gentlemen, flight AW 318 to Lisbon has been delayed due to a technical issue and the weather. New departure time twenty-three forty. Meal vouchers are available at the desk. We apologise for the inconvenience."
    menu:
        th "Twenty-three forty."
        "Do the maths":
            th "Six hours. I land at half past one, Lisbon time. Midnight happens somewhere over France. Klara's question happens without me."
        "Check the app, in case it knows better":
            sd "The app thinks about it, and agrees with the board."
            th "Six hours. I land at half past one. Midnight happens somewhere over France, and Klara's question happens without me."
        "Groan, out loud, with everyone else":
            sd "Three hundred people groan at once. For a second it's almost a choir."
            th "Six hours. Midnight happens somewhere over France. Klara's question happens without me."

    sd "At the desk, a woman in a camel coat has already reached the gate agent. Her voice is low and very, very clear."
    si_q "I have three hundred guests in Lisbon at ten. I am the party. Do you understand? I am the party."
    agent "Madam, I understand completely, and the plane is still in Frankfurt."
    menu:
        "Watch her work":
            th "Freckles, gold hoops, curls she clearly paid a lot of money to look careless. She doesn't shout. She doesn't need to."
        "Give the gate agent a sympathetic wince":
            sd "The gate agent sees it and gives him the smallest nod of a woman who will remember him kindly."
            th "The woman in the camel coat sees it too. Freckles, gold hoops, a look that files him under 'later.'"
        "Read the board as if it's fascinating":
            th "The board is not fascinating. Freckles, gold hoops, curls she clearly paid a lot of money to look careless."

    sd "A pink suitcase covered in stickers rolls past him, pulled by a woman in a pastel cardigan with lilac hair in two buns. She's talking to her phone on a selfie stick."
    ki_q "Chat. Chat. Six hours. I'm going to die here. Tell my accountant I loved him."
    menu:
        "Wave at the camera":
            $ point("kiki", 1)
            ki_q "Chat says hi, random man. Chat says your jacket is giving 'regional manager.'"
            th "Chat is not wrong."
        "Step out of the shot":
            th "Her phone case has more charms on it than my car has parts."
        "Count the charms":
            th "Eleven. Twelve. A tiny plastic axolotl. Her phone case has more charms on it than my car has parts."

    sd "In the corner by the window, a woman in a long black coat sits with her boots up on her suitcase, reading. Black lipstick. She looks up and catches him looking."
    mo_q "Don't."
    menu:
        "\"I didn't say anything.\"":
            $ point("morgan", 1)
            mo_q "You were about to."
        "\"I was only reading your book's cover.\"":
            $ point("morgan", 1)
            mo_q "It hasn't got one. I took it off. That's the point of taking it off."
        "Raise both hands and say nothing":
            mo_q "...Better."
    sd "She goes back to her book. He doesn't see her turn a single page."

    th "Six hours, a whole airport, and Klara in Lisbon. I'm not going to do anything. Obviously."
    th "...Obviously."

    menu:
        th "Klara is still waiting for an answer. Boarding soon??"
        "\"Delayed till 23:40. I'm so sorry. Love you.\"":
            $ phone_time = "17:43"
            phone "{b}Klara ❤{/b}\nNOOO. Ok. Midnight on FaceTime then, and the question can wait for you 💛 Love you more"
            th "Easy. The truth is easy when it costs nothing."
        "\"Boarding now! Love you ❤\"":
            $ phone_time = "17:43"
            phone "{b}Klara ❤{/b}\nlol the app says delayed till 23:40, liar 😂 why would you lie about that"
            th "Because it's a reflex, Klara. Because I lie the way other people crack their knuckles."
            menu:
                "\"haha didn't see the board, sorry\"":
                    phone "{b}You{/b}\nhaha didn't see the board, sorry. 6 hours :( love you"
                    $ suspect(1)
                "\"caught. wishful thinking\"":
                    phone "{b}You{/b}\ncaught 🙈 wishful thinking. 6 hours. love you"
                    phone "{b}Klara ❤{/b}\nidiot 💛 love you more"
    $ phone_time = None

    sd "The gate fills up with the particular despair of people who were nearly somewhere. A man phones his mother. A stag party in matching T-shirts starts singing. The gate agent hands out twelve-euro meal vouchers like a priest giving communion to people who've lost their faith."
    agent "Twelve euros, sir. Valid in all outlets. It will buy you a sandwich, or the feeling of having been given something."
    menu:
        "\"Thank you. Genuinely.\"":
            agent "{dir}(blinking){/dir} Oh. You're the first. I'll put it in my diary."
        "\"Is it valid at the bar?\"":
            agent "It's valid at the bar, sir. Everything is valid at the bar tonight. I may join you."
        "\"Could I have two?\"":
            agent "One per sorrow, sir. Come back when you've got a second one."
    $ earn(12, _("the airline's meal voucher"))
    th "Everyone on this flight is stuck in the same glass box until midnight. Me, three hundred strangers, and the three of them."

    call ema_meet

    th "Right. Six hours. The terminal is a long glass hall with two piers and everything an airport sells to people who can't leave."
    sd "Open the map: every place in the terminal, the clock, and who is where right now. Nobody stays put: people wander, eat, smoke, shop, and come back. Going anywhere takes three minutes; talking, drinking and everything else takes longer."
    sd "Get someone's number and they'll text you: where they've gone, and when something can happen. The texts are on the right of the map."
    sd "Boarding starts at 23:00 and the gate closes at 23:20. Klara will write. Klara will call. What's on you when she sees you is what she sees."
    return
