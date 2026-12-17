## Morgan Vale, 27. Mortuary make-up artist, goth, deadpan, a secret romantic. She can tell when you lie,
## and she likes being asked. Library (until 20:30) → smokers' terrace (19:00–22:00) → gate C30 (from 20:30).

label morgan_1:
    $ flags.add("morgan_seen")
    sd "The quiet zone. She's in the armchair under the reading lamp, boots on the footstool, the book held close. The dust jacket says A PRACTICAL GUIDE TO EMBALMING."
    th "Black lipstick. Silver rings on every finger but one. She looks like the last scene of a music video about a funeral."
    sd "He sits in the armchair opposite. She doesn't look up."
    mo_q "Don't."
    p "You said that already. At the gate."
    mo_q "And yet here you are, not listening."
    p "I haven't said anything."
    mo_q "You were going to say something about my lipstick. Or ask if I'm cold. Or tell me I'd be pretty if I smiled. They always do one of the three."
    p "I was going to ask what you're really reading."
    sd "For the first time, she looks at him properly. Grey eyes, heavy liner, the faintest freckle under one of them."
    mo "Morgan."
    call show_profile("morgan")
    mo "I do make-up for the dead. Funeral homes. My clients never complain, never talk back, and never ask me to smile."
    menu:
        "\"Embalming, huh? Hot.\"":
            mo "That's what my ex said. He was being sarcastic. I wasn't."
            th "I can't tell if that's a joke. I don't think she wants me to be able to tell."
        "\"That isn't a book about embalming.\"":
            mo "...Excuse me?"
            p "Nobody holds an embalming manual like that. Like it's going to be taken away from them. That's a romance novel."
            sd "A long pause. She turns the book around and slides the dust jacket off. The real cover: a pale duke in an open shirt, a woman fainting on him. BITE ME, YOUR GRACE."
            mo "If you tell anyone, I'll do your make-up professionally."
            p "Your secret's safe."
            mo "It's chapter nineteen. He's just found out she's been the one robbing graves the whole time. He's furious. He's also very into it."
            $ point("morgan")
        "\"You'd look less scary if you smiled a bit.\"":
            mo "There it is. Number three."
            sd "She puts her headphones on."
            $ mistake("morgan")

    mo "You keep touching your phone like it's a wedding ring."
    p "Do I?"
    mo "Every forty seconds. Thumb on the edge. People do it at funerals with the order of service. Girlfriend?"
    menu:
        "\"Yeah. In Lisbon. And I'm not a very good boyfriend.\"":
            $ flags.add("morgan_knows")
            mo "Huh."
            mo "Honest. That's rare. People usually lie to me in the first five minutes. Then the dead ones don't, which is why I like them better."
            p "What did I win?"
            mo "Nothing. I just don't hate you yet."
            $ point("morgan")
        "\"No. Single.\"":
            $ flags.add("morgan_lied")
            mo "Mm."
            sd "She looks at his hand on the phone, then back at the book."
            mo "Liar's hands. You've got them. They're very nice hands."

    mo "I'm going out on the terrace at seven. Clove cigarettes and judging aeroplanes. It's the only New Year's tradition I've got."
    p "Is that an invitation?"
    mo "It's a weather report."
    $ set_stage("morgan", 1)
    return


label morgan_2:
    scene bg_terrace with dissolve
    sd "Snow comes in sideways under the heat lamp. She's at the glass fence with a clove cigarette, the smoke sweet and wrong, like a Christmas that went to art school."
    mo "You came out into the cold. For a weather report."
    p "It was a very good weather report."
    mo "I hate New Year's. Everyone pretends they're going to be someone else at midnight. Then on the first of January they're exactly who they were, only hungover."
    mo "At work nobody pretends. That's the only thing I like about death. It's honest about the ending."
    if "morgan_lied" in flags:
        mo "You lied to me, by the way. In the library."
        p "Did I?"
        mo "Your lock screen. A brunette in a sunflower dress, laughing. You've looked at her eleven times since the gate."
        menu:
            "\"Her name's Klara. She's waiting for me in Lisbon. I lied because I wanted you to keep talking to me.\"":
                $ flags.discard("morgan_lied")
                $ flags.add("morgan_knows")
                mo "There. Was that so hard?"
                p "Honestly? Yes."
                mo "Good. It should be."
                $ point("morgan")
            "\"That's my sister.\"":
                mo "You look at your sister like that? Get off my terrace."
                $ mistake("morgan")
                if closed("morgan"):
                    sd "She flicks the cigarette into the snow and walks back inside without looking at him."
                    return
    else:
        mo "Does she know? Klara? That you're 'not a very good boyfriend'?"
        p "She knows I'm late. To everything."
        mo "That's not what I asked."
        th "No. It isn't."

    sd "She turns her back to the fence. The heat lamp paints one side of her face orange, the other side the blue of the runway lights."
    mo "So. Do you want to kiss me, or do you want to stand here and feel bad about it? You can do both. People mostly do both."
    menu:
        "\"Can I kiss you?\"":
            mo "You asked."
            mo "Yes. Obviously yes. I've been waiting for you to ask since chapter nineteen."
            $ point("morgan")
        "Kiss her.":
            sd "He leans in. She stops him with one finger on his chest, a silver ring cold through his shirt."
            mo "Ask."
            p "Can I kiss you?"
            mo "Better. Yes."
        "Make a joke about vampires.":
            mo "Wow. Okay. Yes, I've heard it. Bite me, your grace. Ha ha."
            mo "...Ask me properly and I'll forget you said that."
            p "Can I kiss you?"
            mo "Yes."

    cg "Snow on her eyelashes. She pulls him down by his scarf, and her mouth is cold for exactly one second. Then it isn't."
    cg "Clove and black lipstick. Her rings in his hair. His hands inside her coat, at her waist, and she presses them there with her own, like she's showing him where they're allowed."
    sd "When they break apart she looks at his mouth and laughs, low."
    mo "You're wearing my lipstick. It's on your collar too. You look like you lost a fight with a goth."
    $ mark("lipstick")
    mo "There's a wing on the far side, pier C. Gate C30. Closed for the night, no cameras that work, no lights, and the best view of the runway in this whole airport. I go there when I can't take the people."
    mo "From half eight. If you're still interested. Bring nothing."
    $ set_stage("morgan", 2)
    th "On the map, Gate C30 is open to me now. Somehow."
    return


label morgan_3:
    scene bg_gate_c30 with dissolve
    sd "Gate C30. Rows of empty seats in the dark, the green glow of an exit sign, snow lit up by the runway beyond the glass. Every few minutes a plane's landing lights sweep across the ceiling."
    sd "She's sitting on the floor against the window with her coat open and her phone torch under a red scarf, so the whole corner glows the colour of a dark room."
    mo "You came. Through the security tape and everything."
    p "You said bring nothing."
    mo "I meant a gift. Not your conscience. But that works too."
    sd "He sits next to her. Out on the runway, a de-icing truck blows pink steam across the wing of a plane that isn't his."
    mo "I want to. I want you to know that before anything happens. I'm not doing this because I'm sad, or because it's New Year's. I want to."
    mo "And I want to hear you say it. Out loud. I like hearing it."
    menu:
        "\"I want to. Yes.\"":
            mo "Good."
        "\"I want to. And I'm sorry about Klara, even though she isn't here.\"" if "morgan_knows" in flags:
            mo "So am I, a bit. She's not my problem tonight. You are."
            $ point("morgan")
    mo "If either of us says stop, we stop. No questions, no sulking."
    p "Deal."
    call klara_interrupt("morgan")

    cg "Her coat spread across the row of seats like a black wing. She takes off her rings one by one and drops them into his shirt pocket. \"Hold these. They're cold.\""
    cg "She leads, slow, deliberate, the way she does everything. The landing lights sweep over them and away, and in between it's only the red glow and her breath against his ear."
    cg "The snow outside. Her heel hooked behind his knee. Her laugh when the security tape behind them flaps in the draught and they both freeze, then don't care."
    cg "After. Her head on his chest, her black lipstick everywhere it was never supposed to be, a plane taking off over them, its lights crossing the ceiling like a slow, bright comet."

    mo "That's the first time New Year's has felt honest."
    p "It's not even midnight."
    mo "That's why."
    sd "She fixes her lipstick in the dark window, using her reflection as a mirror, and drops her rings back on one by one."
    mo "Happy New Year, liar."
    $ mark("lipstick")
    $ set_stage("morgan", 3)
    return


## Chats: she's here, but nothing new can happen right now.
label morgan_chat_0:
    sd "Morgan sits at the gate with her headphones on and her boots on her suitcase. Whatever the moment was, it went past."
    mo "We had a window. You didn't use it. That's fine. Most people don't."
    return

label morgan_chat_1:
    if here == "library":
        sd "Morgan, still in the armchair, still on chapter nineteen."
        mo "He's just bitten her. Consensually. There was a whole page about consent. I was very moved."
        mo "Terrace. Seven. Weather report."
    else:
        mo "You again."
        mo "I like that you're not trying too hard. Don't start now."
    return

label morgan_chat_2:
    if here == "terrace":
        sd "Morgan, at the fence, the snow and the smoke."
        mo "Half eight. Gate C30. I don't say things twice. I'm saying it twice."
    else:
        mo "Your collar's still black. You should do something about that. Or don't. I'm not your conscience."
    return

label morgan_chat_3:
    sd "Morgan, at the gate, back in her armchair-posture on a plastic seat, a new chapter."
    mo "Don't look at me like that in front of everyone. People will think we're in love. Which would be tragic. For them."
    return

label morgan_closed:
    sd "Morgan sees him coming and puts her headphones on. She doesn't take them off."
    $ spend(5)
    return

label morgan_not_tonight:
    mo "No."
    mo "You're fun. You're not that fun. Go back to your phone."
    th "Fair."
    return

## You let the plane go. (From the hub: you chose to stay at C30 past the final call.)
label stay_morgan:
    scene bg_gate_c30 with fade
    play sound "audio/sfx/ping.ogg"
    pa "This is the final call for AW 318 to Lisbon. Gate B12 is now closing."
    sd "Neither of them moves."
    sd "At 23:40 the plane they should both be on rolls past the window, slow, lit up, and lifts into the snow."
    mo "You missed your flight."
    p "So did you."
    mo "I was always going to. I hate my sister's fiancé. I hate Lisbon in winter. I was looking for a reason."
    $ clock = 24 * 60
    sd "Midnight. Far off over the city, fireworks go up behind the snow, soft and blurred, like someone else's party seen through a window."
    mo "Happy New Year."
    p "Happy New Year, Morgan."
    play sound "audio/sfx/ringtone.ogg"
    th "My phone. Klara, with the sunflower dress, at midnight, from a rooftop in Lisbon."
    menu:
        "Answer, and tell her the truth.":
            stop sound
            kl "Happy New Year! Are you over France? I can hear—wait. Why can I hear an airport?"
            p "Klara. I'm not on the plane. And I have to tell you why. And it's not just tonight."
            sd "He tells her. All of it. Morgan holds his free hand the whole time and doesn't say a word."
            kl "...I was going to ask you to move here. That was the question."
            kl "Happy New Year, [player_name]."
            sd "She hangs up."
            $ unlock_ending("clean_break")
        "Let it ring.":
            sd "He turns the phone face down on the carpet. It rings and rings, and buzzes along the floor like something trying to get away."
            mo "You'll have to answer it eventually."
            p "Not this year."
            stop sound
    $ unlock_ending("stay_morgan")
    jump game_end
