## 31 December, 17:38, gate B12. The delay, the three women, Klara's first message, Ema (story/ema.rpy), the map.

label intro:
    call title_card("LAYOVER", _("31 December · six hours to midnight"))
    scene bg_gate_b12 with fade
    $ play_place("gate_b12")
    $ place_caption(_("Gate B12 · Terminal 2"))

    sd "The departures board above the desk. Every line is green except one."
    th "AW 318 to Lisbon. Departs 17:40. It's 17:38, and nobody is boarding."
    th "My name is [player_name]. I'm twenty-nine, I sell scheduling software to dentists, and I'm a good boyfriend in every way you can see from the outside."

    sd "His phone lights up. The lock screen: a woman with dark hair in a sunflower dress, laughing at whoever is holding the camera."
    phone "{b}Klara ❤{/b}\nBoarding soon?? Champagne is in the fridge. I have a question for you at midnight 😘"
    th "Klara. My girlfriend of four years. The best person I know, by a distance I try not to measure."
    call show_profile("klara")
    th "Fourteen months ago she got the job in Lisbon, and we said long distance would be easy. For her it has been."
    th "For me it's been... a very full calendar."
    phone "{b}Dentist 🦷{/b}\nHappy NYE handsome. Shame you're away 😈"
    th "\"Dentist\" is Petra. \"Gym Mark\" is Nina. I'm not proud of the system. I'm a little proud of the system."
    sd "He deletes the message. His thumb hovers over Klara's."

    play sound "audio/sfx/ping.ogg"
    sd "The board flips. AW 318 · DELAYED · 23:40."
    pa "Ladies and gentlemen, flight AW 318 to Lisbon has been delayed due to a technical issue and the weather. New departure time twenty-three forty. Meal vouchers are available at the desk. We apologise for the inconvenience."
    th "Twenty-three forty. Six hours. I land at half past one, Lisbon time. Midnight happens somewhere over France."
    th "Klara's question happens without me."

    sd "At the desk, a woman in a camel coat has already reached the gate agent. Her voice is low and very, very clear."
    si_q "I have three hundred guests in Lisbon at ten. I am the party. Do you understand? I am the party."
    agent "Madam, I understand completely, and the plane is still in Frankfurt."
    th "Freckles, gold hoops, curls she clearly paid a lot of money to look careless. She doesn't shout. She doesn't need to."

    sd "A pink suitcase covered in stickers rolls past him, pulled by a woman in a pastel cardigan with lilac hair in two buns. She's talking to her phone on a selfie stick."
    ki_q "Chat. Chat. Six hours. I'm going to die here. Tell my accountant I loved him."
    th "Her phone case has more charms on it than my car has parts."

    sd "In the corner by the window, a woman in a long black coat sits with her boots up on her suitcase, reading. Black lipstick. She looks up and catches him looking."
    mo_q "Don't."
    p "I didn't say anything."
    mo_q "You were about to."
    sd "She goes back to her book. He doesn't see her turn a single page."

    th "Six hours. Klara in Lisbon. A whole airport between now and midnight."
    th "I'm not going to do anything. Obviously."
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
            phone "{b}You{/b}\nhaha didn't see the board, sorry. 6 hours :( love you"
            $ suspect(1)
    $ phone_time = None

    sd "The gate fills up with the particular despair of people who were nearly somewhere. A man phones his mother. A stag party in matching T-shirts starts singing. The gate agent hands out twelve-euro meal vouchers like a priest giving communion to people who've lost their faith."
    agent "Twelve euros, sir. Valid in all outlets. It will buy you a sandwich, or the feeling of having been given something."
    $ earn(12, _("the airline's meal voucher"))
    th "Everyone on this flight is stuck in the same glass box until midnight. Me, three hundred strangers, and the three of them."

    call ema_meet

    th "Right. Six hours. The terminal is a long glass hall with two piers and everything an airport sells to people who can't leave."
    sd "Open the map: every place in the terminal, the clock, and who is where right now. Nobody stays put: people wander, eat, smoke, shop, and come back. Going anywhere takes five minutes; talking, drinking and everything else takes longer."
    sd "Get someone's number and they'll text you: where they've gone, and when something can happen. The texts are on the right of the map."
    sd "Boarding starts at 23:00 and the gate closes at 23:20. Klara will write. Klara will call. What's on you when she sees you is what she sees."
    return
