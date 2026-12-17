## Morgan Vale, 27. Mortuary make-up artist, goth, deadpan, a secret romantic. She can tell when you lie,
## and she likes being asked. She moves around the terminal (library, smokers' terrace, food court, Duty Free;
## SCHEDULES in state.rpy). You can meet her anywhere; the kiss happens on the terrace (from 19:00); then she
## texts you a time at gate C30, the closed wing.
##
## What she likes: honesty, being asked, someone who doesn't flinch at the dead. Smooth lines bore her; telling
## her to smile, or lying to her face twice, costs you.

label morgan_1:
    $ flags.add("morgan_seen")
    if here == "library":
        sd "The quiet zone. She's in the armchair under the reading lamp, boots on the footstool, the book held close. The dust jacket says A PRACTICAL GUIDE TO EMBALMING."
        th "Black lipstick. Silver rings on every finger but one. She looks like the last scene of a music video about a funeral."
        sd "He sits in the armchair opposite. She doesn't look up."
    elif here == "terrace":
        sd "The smokers' terrace, a cage of glass and wire on the roof of pier B, snow coming in sideways under the heat lamp. She's at the fence with a clove cigarette, a book held close in one gloved hand. The dust jacket says A PRACTICAL GUIDE TO EMBALMING."
        th "Black lipstick. Silver rings on every finger but one. She looks like the last scene of a music video about a funeral."
        sd "He doesn't smoke. He leans on the fence next to her anyway. She doesn't look up."
    elif here == "food_court":
        sd "The food court, the corner table nobody wants, under the light that flickers. A paper cone of chips she isn't eating, and a book held close. The dust jacket says A PRACTICAL GUIDE TO EMBALMING."
        th "Black lipstick. Silver rings on every finger but one. She looks like the last scene of a music video about a funeral."
        sd "He sits across from her with his coffee. She doesn't look up."
    elif here == "duty_free":
        sd "Duty Free, the perfume aisle. She's reading in front of a wall of pink bottles, as if she's daring them to try something. The dust jacket says A PRACTICAL GUIDE TO EMBALMING."
        th "Black lipstick. Silver rings on every finger but one. She looks like the last scene of a music video about a funeral."
        sd "He picks up a tester he doesn't want and stands next to her. She doesn't look up."
    else:
        sd "The far end of the row at B12, where the seats face the dark window. She's reading, the book held close. The dust jacket says A PRACTICAL GUIDE TO EMBALMING."
        th "Black lipstick. Silver rings on every finger but one. She looks like the last scene of a music video about a funeral."
        sd "He sits two seats down. She doesn't look up."
    mo_q "Don't."
    p "You said that already. By the departures board."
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
            $ flags.add("morgan_book")
            $ point("morgan")
        "\"You'd look less scary if you smiled a bit.\"":
            mo "There it is. Number three."
            sd "She puts her headphones on. After a long minute, she takes one side off again, without looking at him."
            mo "That was a test. You failed it. I'm giving you one more because this airport's boring."
            $ mistake("morgan")

    p "What's it like? The dead."
    mo "Quiet. Cold hands, but you get used to that. You talk to them while you work. Everyone does, nobody admits it."
    mo "The families come in and they want them to look 'peaceful.' Nobody looks peaceful. People look like themselves. My job is to make them look like themselves one last time."
    mo "Last week I did an old man's eyebrows. His wife told me he'd combed them up every morning for sixty years, like a little owl. So I combed them up. She cried for an hour. Good crying."
    menu:
        "\"That's beautiful.\"":
            mo "It's a job. A good one."
            sd "She looks down at the book, but her mouth does something small at one corner."
            $ point("morgan")
        "\"Doesn't it make you sad?\"":
            mo "Everything makes me sad. This makes me sad in a useful way."
        "\"I couldn't do it.\" (smooth)":
            mo "Nobody asked you to."

    sd "A few metres away, a man in a suit is asleep sitting up, a book about leadership open on his face. A teenage couple share one set of headphones. An old woman is knitting something enormous and red."
    mo "Do you want to play a game? It's the only one I play. You look at someone and guess their secret."
    p "Sure."
    mo "Him. The leadership book."
    menu:
        "\"He's been fired, and he hasn't told his wife.\"":
            mo "Ooh. Bleak. I like it. I'd have said he's in love with his leadership coach, but yours is sadder."
            $ point("morgan")
        "\"He's just tired.\"":
            mo "That's not a secret, that's a symptom. Try harder."
        "\"He's a spy.\"":
            mo "Everyone says spy. Nobody's a spy. Spies don't fly economy."
    mo "My turn. You."
    sd "She looks at him for a long time. It's very uncomfortable. He suspects it's meant to be."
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

    mo "My sister's getting engaged on New Year's Day, in Lisbon, to a man called Hugo who does triathlons. He's going to propose on a boat. I've been told to wear colour."
    p "Are you going to?"
    mo "I bought a dark green dress. It's colour. Technically."
    mo "Same flight as you, before you ask. B12. I watched you get the news. You took it like a man who's been told he has to stay for dessert."
    if here == "terrace":
        mo "This terrace is mine tonight, by the way. Clove cigarettes and judging aeroplanes. It's the only New Year's tradition I've got."
        mo "Come back later, when it's dark enough. I'll text you the weather."
    else:
        mo "Later I'll be out on the smokers' terrace. Clove cigarettes and judging aeroplanes. It's the only New Year's tradition I've got."
        mo "I'll text you the weather."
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
    sd "A plane taxies past beyond the fence, all its windows lit, faces in them like a string of tiny lanterns."
    mo "Do you want to play another game? This one's called Truth. There's no dare. Dares are for people who are scared of the truth."
    p "Go on."
    mo "First one's easy. What's the worst thing you've ever done that nobody knows about?"
    menu:
        "Tell her the truth: the other women, the system, the names in his phone.":
            sd "He tells her. Petra saved as Dentist. Nina saved as Gym Mark. Fourteen months. He's never said it out loud before. It sounds smaller and much worse."
            mo "Hm."
            mo "That's not the worst thing. The worst thing is that you're good at it."
            p "Yeah."
            mo "Thank you for telling me. Really. I'm not going to make it into anything. I just like knowing what's in a room."
            $ flags.add("morgan_truth")
            $ point("morgan")
        "\"I once let my brother take the blame for a broken window.\"":
            mo "That's a story you tell at dinner parties. That's not a truth."
            mo "I'll let you have it. Next time I won't."
        "\"I don't really do bad things.\" (smooth)":
            mo "Everyone does bad things. People who say they don't are the ones I end up doing make-up for after a very long, very unpleasant funeral."
    p "My turn. Why do you really hate New Year's?"
    mo "{dir}(a long drag){/dir} Because my dad died on the second of January. Four years ago. And every year everyone's so happy on the thirty-first, and I'm counting down to something else."
    mo "Don't say sorry. Everyone says sorry. Say something else."
    menu:
        "\"What was he like?\"":
            mo "Loud. A terrible singer. He did the make-up for our school plays because nobody else would, and he was awful at it, and everyone looked like a clown, even in Macbeth."
            mo "...That's probably why I do this. I never thought about it like that."
            sd "She laughs, a short surprised sound, and wipes one eye with the side of her thumb, very fast, so the liner doesn't run."
            $ point("morgan")
        "Don't say anything. Just stand next to her.":
            sd "He stands next to her at the fence. Their shoulders touch through two coats. She doesn't move away."
            $ point("morgan")
        "\"Sorry.\"":
            mo "I said not to say that."
            mo "...It's fine. Reflexes. You're not the first."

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
    cg "She kisses slowly, like she's reading him. When he tries to hurry she bites his lip, just enough, and he stops trying to hurry."
    sd "When they break apart she looks at his mouth and laughs, low."
    mo "You're wearing my lipstick. It's on your collar too. You look like you lost a fight with a goth."
    $ mark("lipstick")
    mo "There's a wing on the far side, pier C. Gate C30. Closed for the night, no cameras that work, no lights, and the best view of the runway in this whole airport. I go there when I can't take the people."
    mo "I'll text you when. If you're still interested. Bring nothing."
    $ set_stage("morgan", 2)
    th "On the map, Gate C30 is open to me now. Somehow."
    return


label morgan_3:
    scene bg_gate_c30 with dissolve
    sd "Gate C30. Rows of empty seats in the dark, the green glow of an exit sign, snow lit up by the runway beyond the glass. Every few minutes a plane's landing lights sweep across the ceiling."
    sd "She's sitting on the floor against the window with her coat open and her phone torch under a red scarf, so the whole corner glows the colour of a dark room."
    mo "You came. Through the security tape and everything."
    if rdv_tries["morgan"] >= 2:
        mo "The second time. I nearly didn't come back myself. Turns out I'm bad at giving up. Don't tell anyone."
    p "You said bring nothing."
    mo "I meant a gift. Not your conscience. But that works too."
    sd "He sits next to her. Out on the runway, a de-icing truck blows pink steam across the wing of a plane that isn't his."
    mo "Do you know what I like about this gate? It's a place for leaving, and nobody's leaving from it. It's like a church on a Tuesday."
    if "morgan_book" in flags:
        mo "I finished chapter nineteen. He forgave her. Then she bit him. It was very healthy."
        p "Did they get married?"
        mo "I don't know yet. I stopped. I wanted to save the ending for something."
    mo "Can I tell you a weird thing? I've done my own funeral make-up plan. It's in a drawer. Very specific. Purple, not black. Everyone will expect black."
    menu:
        "\"What else is in the plan?\"":
            mo "No hymns. One song, the one my dad used to sing badly in the car. And no one's allowed to say 'she's in a better place.' I'll be in a box. It's not a better place. It's a box."
            mo "And someone has to read the last chapter of whatever I was reading. Out loud. Even if it's filthy."
            p "Especially if it's filthy."
            mo "Especially if it's filthy. You get it."
            $ point("morgan")
        "\"That's the most goth thing I've ever heard.\"":
            mo "Thank you. I've been working on it since I was fourteen."
        "\"Can we not talk about funerals right now?\"":
            mo "Fair. I forget not everyone finds it relaxing."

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
    sd "Far down the pier, a door bangs. Footsteps on the moving walkway that isn't moving. A torch beam, swinging, coming closer."
    call guard_pass
    cg "The snow outside. Her heel hooked behind his knee. Her laugh when the security tape behind them flaps in the draught and they both freeze, then don't care."
    cg "After. Her head on his chest, her black lipstick everywhere it was never supposed to be, a plane taking off over them, its lights crossing the ceiling like a slow, bright comet."

    mo "That's the first time New Year's has felt honest."
    p "It's not even midnight."
    mo "That's why."
    sd "She fixes her lipstick in the dark window, using her reflection as a mirror, and drops her rings back on one by one. She counts them. One is missing. He finds it in his pocket and puts it on her finger himself, and she lets him, and neither of them says anything about it."
    mo "Happy New Year, liar."
    $ mark("lipstick")
    $ set_stage("morgan", 3)
    return


## Chats: she's here, but nothing new can happen right now.
label morgan_chat_0:
    sd "Morgan sits at the gate with her headphones on and her boots on her suitcase. Whatever the moment was, it went past."
    mo "We had a window. You didn't use it. That's fine. Most people don't."
    return

## Between meeting her and the terrace (stage 1). At the gate it's late, and the terrace is over.
label morgan_chat_1:
    if here == "gate_b12":
        mo "You again."
        mo "I waited on the terrace. Not long. Long enough to finish a cigarette I didn't want."
    elif "morgan_c1a" not in flags:
        $ flags.add("morgan_c1a")
        sd "Morgan, still on chapter nineteen."
        mo "He's just bitten her. Consensually. There was a whole page about consent. I was very moved."
        mo "When the weather's right, I'll text you. That's the weather report."
    elif "morgan_c1b" not in flags:
        $ flags.add("morgan_c1b")
        sd "Morgan is watching the old woman with the knitting, a few seats away, who has fallen asleep with the needles still in her hands. She has followed Morgan round the terminal all evening, or Morgan has followed her."
        mo "She's been knitting the same scarf since five o'clock. It's three metres long. I think it's for someone tall. Or someone she misses a lot."
        mo "Sit. Don't talk. I like it when people can sit without talking."
        sd "He sits. They don't talk. It's the nicest ten minutes he's had since the board went red."
    else:
        mo "I like that you're not trying too hard. Don't start now."
    return

## Between the terrace and C30 (stage 2).
label morgan_chat_2:
    if "morgan_rdv_over" in flags:
        if "morgan_over_said" not in flags:
            $ flags.add("morgan_over_said")
            sd "Morgan has her headphones on. She takes one side off, which is more than he expected."
            mo "We had a window. Twice. You didn't use it. That's fine. Most people don't."
            mo "I'm not angry. I'm just going to remember it, which is worse."
        else:
            sd "Morgan's headphones stay on. She lifts two fingers from her book, which is a wave, technically."
        return
    if "morgan_stood_up" in flags and "morgan_stood_up_said" not in flags:
        $ flags.add("morgan_stood_up_said")
        sd "Morgan doesn't look up when he arrives. She turns a page she hasn't read."
        mo "I sat on a cold floor for an hour. With a torch under a scarf. Like an idiot in a music video."
        menu:
            "\"I'm sorry. I got stuck. No excuse.\"":
                mo "No excuse. Good. Excuses are lies with better posture."
                mo "Check your phone. I don't do this three times."
                $ point("morgan")
            "\"Something came up.\"":
                mo "Something. Or someone. You don't have to tell me which. I can smell it either way."
                mo "The time's on your phone. Last one."
            "Say nothing. Sit down next to her.":
                sd "He sits. After a minute she tilts her head onto his shoulder, very briefly, like it was an accident."
                mo "That's the right answer, by the way. I'm not going to tell you why."
                $ point("morgan")
        return
    if here == "gate_b12":
        mo "Your collar's still black. You should do something about that. Or don't. I'm not your conscience."
    elif "morgan_c2a" not in flags:
        $ flags.add("morgan_c2a")
        sd "Morgan, with snow still melting in her hair from the terrace."
        mo "Gate C30. Check your phone. I don't say things twice. I'm saying it twice."
    elif "morgan_c2b" not in flags:
        $ flags.add("morgan_c2b")
        if here == "terrace":
            sd "Morgan is catching snowflakes on the sleeve of her black coat and looking at them very closely before they melt."
            mo "Every single one is different. You know that's true? People think it's a thing you say to children. It's true."
            mo "I find that very upsetting, for some reason."
        else:
            sd "Morgan is reading the departures board like it's a list of the dead. She knows which flights are going to be cancelled before the board does."
            mo "Bucharest. Gone. I could feel it."
            sd "Three seconds later, Bucharest goes red."
    else:
        mo "You keep finding me. That's either romantic or a security concern."
    return

label morgan_chat_3:
    if "morgan_c3a" not in flags:
        $ flags.add("morgan_c3a")
        sd "Morgan, back in her armchair posture on whatever seat she's found, a new chapter."
        mo "Don't look at me like that in front of everyone. People will think we're in love. Which would be tragic. For them."
    else:
        sd "Morgan doesn't look up from her book. She just holds it slightly to the side so he can see the page: chapter twenty-two. Someone has underlined a sentence in pencil. {i}He was hers, briefly, and briefly was enough.{/i}"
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
    mo "I was always going to. I hate Hugo. I hate boats. I hate Lisbon in winter. I was looking for a reason."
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
