## Morgan Vale, 27. Mortuary make-up artist, goth, deadpan, a secret romantic. She can tell when you lie,
## and she likes being asked. She moves around the terminal (library, smokers' terrace, food court, Duty Free;
## SCHEDULES in state.rpy). You can meet her anywhere; the kiss happens on the terrace (from 19:00) once she's
## close enough to you (KISS_NEED); then she texts you a time at gate C30, the closed wing (SEX_NEED).
##
## How to talk to her: slowly. Be honest, ask real questions, be comfortable with silence and with the dead.
## Flirting early, flattery and smooth lines cool her (cool()); telling her to smile, or lying to her face
## twice, is a mistake. Most answers change nothing: they're there so you're always in the conversation.
## (good=True) marks the answer she likes best; the automated tests use it.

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
    menu:
        "\"Don't what?\"":
            $ point("morgan", 1)
            mo_q "Whatever you were about to do. Everyone's about to do something."
        "Say nothing. Get your own book out." (good=True):
            $ point("morgan", 3)
            sd "He hasn't got a book. He gets out the in-flight magazine he stole from the last flight and reads an article about Portuguese tiles. Very seriously."
            sd "After a while, without looking up, she turns her page. It sounds like approval."
        "\"Don't worry, I'm not going to hit on you.\"":
            $ point("morgan", 1)
            mo_q "That's what people say right before they hit on me."
    p "You said that already, by the way. By the departures board."
    mo_q "And yet here you are, not listening."
    menu:
        "\"I haven't said anything.\"":
            $ point("morgan", 1)
            mo_q "You were going to say something about my lipstick. Or ask if I'm cold. Or tell me I'd be pretty if I smiled. They always do one of the three."
        "\"I'm listening. I'm just also sitting here.\"" (good=True):
            $ point("morgan", 3)
            mo_q "...That's annoyingly reasonable."
            mo_q "Most men say something about my lipstick. Or ask if I'm cold. Or tell me I'd be pretty if I smiled."
        "\"Love the lipstick, by the way.\" (flirt)":
            $ point("morgan", 0)
            mo_q "There it is. Number one of three."
            mo_q "The other two are 'aren't you cold' and 'you'd be pretty if you smiled.' I'm keeping score."
    menu:
        "\"What are you really reading?\"" (good=True):
            $ point("morgan", 3)
            sd "For the first time, she looks at him properly. Grey eyes, heavy liner, the faintest freckle under one of them."
        "\"Aren't you cold?\"":
            $ point("morgan", 1)
            mo_q "Number two. Unbelievable."
            sd "But she looks at him properly for the first time, if only to see what kind of man asks. Grey eyes, heavy liner, the faintest freckle under one of them."
        "\"You'd look less scary if you smiled a bit.\"":
            $ point("morgan", 0)
            mo_q "There it is. Number three. The full set."
            sd "She puts her headphones on. After a long minute, she takes one side off again, without looking at him."
            mo_q "That was a test. You failed it. I'm giving you one more because this airport's boring."
            $ mistake("morgan")
    mo "Morgan."
    call show_profile("morgan")
    mo "I do make-up for the dead. Funeral homes. My clients never complain, never talk back, and never ask me to smile."
    menu:
        "\"Embalming, huh? Hot.\" (flirt)":
            $ point("morgan", 0)
            mo "That's what my ex said. He was being sarcastic. I wasn't."
            th "I can't tell if that's a joke. I don't think she wants me to be able to tell."
        "\"That isn't a book about embalming.\"" (good=True):
            $ point("morgan", 3)
            mo "...Excuse me?"
            p "Nobody holds an embalming manual like that. Like it's going to be taken away from them. That's a romance novel."
            sd "A long pause. She turns the book around and slides the dust jacket off. The real cover: a pale duke in an open shirt, a woman fainting on him. BITE ME, YOUR GRACE."
            mo "If you tell anyone, I'll do your make-up professionally."
            menu:
                "\"Your secret's safe.\"":
                    $ point("morgan", 1)
                    mo "It had better be. I know where the bodies are. Professionally."
                "\"What chapter are you on?\"" (good=True):
                    $ point("morgan", 3)
                    mo "Nineteen. He's just found out she's been the one robbing graves the whole time. He's furious. He's also very into it."
                "\"Can I borrow it after?\"":
                    $ point("morgan", 1)
                    mo "No. Buy your own. Support the arts."
            $ flags.add("morgan_book")
        "\"Do they really never complain?\"":
            $ point("morgan", 1)
            mo "One sat up once. Gas. I screamed so loud the florist next door called the police."
            mo "That's the only time I've screamed at work. I'd like it to stay that way."

    menu:
        "\"What's it like? The dead.\"" (good=True):
            $ point("morgan", 3)
            mo "Quiet. Cold hands, but you get used to that. You talk to them while you work. Everyone does, nobody admits it."
        "\"Doesn't it creep you out?\"":
            $ point("morgan", 1)
            mo "No. The living creep me out. The dead keep still and let you work."
        "\"I'd rather talk about you than dead people.\" (flirt)":
            $ point("morgan", 0)
            mo "They're the most interesting thing about me. Pick something else and you'll be bored in a minute."
    mo "The families come in and they want them to look 'peaceful.' Nobody looks peaceful. People look like themselves. My job is to make them look like themselves one last time."
    mo "Last week I did an old man's eyebrows. His wife told me he'd combed them up every morning for sixty years, like a little owl. So I combed them up. She cried for an hour. Good crying."
    menu:
        "\"That's beautiful.\"":
            $ point("morgan", 1)
            mo "It's a job. A good one."
            sd "She looks down at the book, but her mouth does something small at one corner."
        "Say nothing for a moment. Then: \"Like a little owl.\"" (good=True):
            $ point("morgan", 3)
            sd "She looks at him like he's said something in a language she didn't know he spoke."
            mo "Yeah. Like a little owl."
        "\"Doesn't it make you sad?\"":
            $ point("morgan", 1)
            mo "Everything makes me sad. This makes me sad in a useful way."
        "\"I couldn't do it.\" (smooth)":
            $ point("morgan", 1)
            mo "Nobody asked you to."

    sd "A few metres away, a man in a suit is asleep sitting up, a book about leadership open on his face. A teenage couple share one set of headphones. An old woman is knitting something enormous and red."
    mo "Do you want to play a game? It's the only one I play. You look at someone and guess their secret."
    menu:
        "\"Sure.\"":
            $ point("morgan", 1)
            pass
        "\"Only if you go first.\"" (good=True):
            $ point("morgan", 3)
            mo "Coward. Fine."
            mo "The teenagers. They've broken up. They're flying home to tell their parents they're still together, because the tickets were already bought."
            p "That's dark."
            mo "That's love at nineteen."
        "\"Is this how you flirt?\" (flirt)":
            $ point("morgan", 0)
            mo "If I were flirting you'd know. You'd be very confused, but you'd know."
    mo "Him. The leadership book."
    menu:
        "\"He's been fired, and he hasn't told his wife.\"" (good=True):
            $ point("morgan", 3)
            mo "Ooh. Bleak. I like it. I'd have said he's in love with his leadership coach, but yours is sadder."
        "\"He's just tired.\"":
            $ point("morgan", 1)
            mo "That's not a secret, that's a symptom. Try harder."
        "\"He's a spy.\"":
            $ point("morgan", 1)
            mo "Everyone says spy. Nobody's a spy. Spies don't fly economy."
    mo "The knitting lady. Go."
    menu:
        "\"It's for someone who isn't here any more.\"" (good=True):
            $ point("morgan", 3)
            sd "Morgan looks at the old woman for a long time."
            mo "Yeah. That's what I thought too. Three metres. That's a lot of missing someone."
        "\"She's knitting a getaway rope.\"":
            $ point("morgan", 1)
            sd "Morgan snorts, very quietly, into her sleeve. She seems annoyed about it."
        "\"She's just a nice old lady.\"":
            $ point("morgan", 1)
            mo "Nobody is just a nice old lady. That's the first rule of funerals."
    mo "My turn. You."
    sd "She looks at him for a long time. It's very uncomfortable. He suspects it's meant to be."
    menu:
        "Hold her gaze.":
            $ point("morgan", 1)
            sd "He holds it. She doesn't blink. He loses, obviously."
        "Look away at the window.":
            $ point("morgan", 1)
            sd "He looks at the snow instead. She keeps looking at him. He can feel it on the side of his face like sunburn."
        "\"Do I have something on my face?\"":
            $ point("morgan", 1)
            mo "Guilt, mostly."
    mo "You keep touching your phone like it's a wedding ring."
    menu:
        "\"Do I?\"":
            $ point("morgan", 2)
        "Put the phone in your pocket" (good=True):
            $ point("morgan", 3)
            mo "Now you're touching your pocket."
        "\"It's a nervous habit.\"":
            $ point("morgan", 1)
            mo "Everything's a nervous habit if you're honest about it."
    mo "Every forty seconds. Thumb on the edge. People do it at funerals with the order of service. Girlfriend?"
    menu:
        "\"Yeah. In Lisbon. And I'm not a very good boyfriend.\"" (good=True):
            $ point("morgan", 3)
            $ flags.add("morgan_knows")
            mo "Huh."
            mo "Honest. That's rare. People usually lie to me in the first five minutes. Then the dead ones don't, which is why I like them better."
            menu:
                "\"What did I win?\"":
                    $ point("morgan", 1)
                    mo "Nothing. I just don't hate you yet."
                "\"Do you always ask strangers that?\"":
                    $ point("morgan", 1)
                    mo "Only the ones with liar's hands. Yours turned out to be honest hands. Disappointing, slightly."
        "\"It's complicated.\"":
            $ point("morgan", 1)
            mo "It's never complicated. It's just long."
            sd "She lets it go. He's not sure that's a good thing."
        "\"No. Single.\"":
            $ point("morgan", 0)
            $ flags.add("morgan_lied")
            mo "Mm."
            sd "She looks at his hand on the phone, then back at the book."
            mo "Liar's hands. You've got them. They're very nice hands."

    mo "My sister's getting engaged on New Year's Day, in Lisbon, to a man called Hugo who does triathlons. He's going to propose on a boat. I've been told to wear colour."
    menu:
        "\"Are you going to?\"":
            $ point("morgan", 1)
            mo "I bought a dark green dress. It's colour. Technically."
        "\"What colour?\"" (good=True):
            $ point("morgan", 3)
            mo "Dark green. It's colour. Technically. The shop assistant said it 'really comes alive in sunlight.' I've never been in sunlight."
        "\"You'd look amazing in red.\" (flirt)":
            $ point("morgan", 0)
            mo "I'd look like a stop sign. I bought dark green. It's colour. Technically."
    mo "Same flight as you, before you ask. B12. I watched you get the news. You took it like a man who's been told he has to stay for dessert."
    if here == "terrace":
        mo "This terrace is mine tonight, by the way. Clove cigarettes and judging aeroplanes. It's the only New Year's tradition I've got."
        mo "Come back later, when it's dark enough. I'll text you the weather."
    else:
        mo "Later I'll be out on the smokers' terrace. Clove cigarettes and judging aeroplanes. It's the only New Year's tradition I've got."
        mo "I'll text you the weather."
    menu:
        "\"Is that an invitation?\"":
            $ point("morgan", 1)
            mo "It's a weather report."
        "\"I'll bring a coat.\"" (good=True):
            $ point("morgan", 3)
            mo "Bring two. I never bring one."
        "\"It's a date.\" (flirt)":
            $ point("morgan", 0)
            mo "It's a weather report. Don't make it a date. Dates have expectations. Weather just happens."
    $ set_stage("morgan", 1)
    return


label morgan_2:
    scene bg_terrace with dissolve
    sd "Snow comes in sideways under the heat lamp. She's at the glass fence with a clove cigarette, the smoke sweet and wrong, like a Christmas that went to art school."
    $ shot("mid")
    mo "You came out into the cold. For a weather report."
    menu:
        "\"It was a very good weather report.\"":
            $ point("morgan", 1)
            mo "I put work into it."
        "Stand next to her at the fence. Don't say anything yet." (good=True):
            $ point("morgan", 3)
            sd "They watch the snow for a while. A baggage cart goes past below with nobody driving it, apparently. She points at it with her cigarette, and that's the whole conversation, and it's a good one."
        "\"You look great out here.\" (flirt)":
            $ point("morgan", 1)
            mo "I look like a crow in a car park. But thank you for lying. It's festive."
    mo "I hate New Year's. Everyone pretends they're going to be someone else at midnight. Then on the first of January they're exactly who they were, only hungover."
    menu:
        "\"What would you change, if you did pretend?\"" (good=True):
            $ point("morgan", 3)
            mo "Nothing. That's the problem. I like who I am. I just don't like where she is."
        "\"I like New Year's.\"":
            $ point("morgan", 1)
            mo "Of course you do. You've got someone waiting at midnight."
        "\"So let's make it different this year.\" (flirt)":
            $ point("morgan", 0)
            mo "That's a line from a perfume advert. I can smell it from here."
    mo "At work nobody pretends. That's the only thing I like about death. It's honest about the ending."
    sd "A plane taxies past beyond the fence, all its windows lit, faces in them like a string of tiny lanterns."
    menu:
        "\"Look at them. All going somewhere.\"":
            $ point("morgan", 1)
            mo "All going somewhere on time. I hate them a little."
        "Count the windows with her.":
            $ point("morgan", 1)
            sd "She counts under her breath. He counts out loud. They get different numbers. They argue about it. She wins, because she says she counts dead people for a living and he can't compete with that."
        "\"Do you ever wish you were on one of those?\"" (good=True):
            $ point("morgan", 3)
            mo "Every day. Not to go anywhere. Just to be between places. Nobody expects anything of you between places."
    mo "Do you want to play another game? This one's called Truth. There's no dare. Dares are for people who are scared of the truth."
    menu:
        "\"Go on.\"" (good=True):
            $ point("morgan", 3)
        "\"What if I don't like the questions?\"":
            $ point("morgan", 1)
            mo "Then you'll lie, and I'll know, and we'll both have learned something."
        "\"Truth or kiss?\" (flirt)":
            $ point("morgan", 0)
            mo "That isn't a game. That's a bargain. I don't bargain."
    mo "First one's easy. What's the worst thing you've ever done that nobody knows about?"
    menu:
        "Tell her the truth: the other women, the system, the names in his phone." (good=True):
            $ point("morgan", 3)
            sd "He tells her. Petra saved as Dentist. Nina saved as Gym Mark. Fourteen months. He's never said it out loud before. It sounds smaller and much worse."
            mo "Hm."
            mo "That's not the worst thing. The worst thing is that you're good at it."
            menu:
                "\"Yeah.\"":
                    $ point("morgan", 1)
                    pass
                "\"I don't want to be.\"":
                    $ point("morgan", 1)
                    mo "Then stop practising."
            mo "Thank you for telling me. Really. I'm not going to make it into anything. I just like knowing what's in a room."
            $ flags.add("morgan_truth")
        "\"I once let my brother take the blame for a broken window.\"":
            $ point("morgan", 1)
            mo "That's a story you tell at dinner parties. That's not a truth."
            mo "I'll let you have it. Next time I won't."
        "\"I don't really do bad things.\" (smooth)":
            $ point("morgan", 0)
            mo "Everyone does bad things. People who say they don't are the ones I end up doing make-up for after a very long, very unpleasant funeral."
    menu:
        "\"My turn. Why do you really hate New Year's?\"" (good=True):
            $ point("morgan", 3)
        "\"My turn. What's the worst thing you've done?\"":
            $ point("morgan", 1)
            mo "I put a dead man's toupee on backwards and didn't notice until the viewing. His son laughed for the first time in a week. I'm still not sure if that's the worst or the best thing."
            mo "That's not the question you want to ask, though. Ask the real one."
            menu:
                "\"Why do you really hate New Year's?\"" (good=True):
                    $ point("morgan", 3)
                "\"What's the real one?\"":
                    $ point("morgan", 1)
                    mo "You know what it is. Ask it."
                    p "Why do you really hate New Year's?"
    mo "{dir}(a long drag){/dir} Because my dad died on the second of January. Four years ago. And every year everyone's so happy on the thirty-first, and I'm counting down to something else."
    mo "Don't say sorry. Everyone says sorry. Say something else."
    menu:
        "\"What was he like?\"" (good=True):
            $ point("morgan", 3)
            mo "Loud. A terrible singer. He did the make-up for our school plays because nobody else would, and he was awful at it, and everyone looked like a clown, even in Macbeth."
            mo "...That's probably why I do this. I never thought about it like that."
            sd "She laughs, a short surprised sound, and wipes one eye with the side of her thumb, very fast, so the liner doesn't run."
        "Don't say anything. Just stand next to her.":
            $ point("morgan", 2)
            sd "He stands next to her at the fence. Their shoulders touch through two coats. She doesn't move away."
        "\"Sorry.\"":
            $ point("morgan", 1)
            mo "I said not to say that."
            mo "...It's fine. Reflexes. You're not the first."
    mo "Your turn again. Ask me anything. One more."
    menu:
        "\"Why did you talk to me at the gate?\"" (good=True):
            $ point("morgan", 3)
            mo "I didn't. I told you not to. You're the one who kept coming."
            mo "...You looked like someone who'd just been told the truth about something. I like that look. It doesn't last."
        "\"Have you got someone? Waiting?\"":
            $ point("morgan", 1)
            mo "My sister. Hugo. A boat. And a goldfish my neighbour is feeding, badly."
        "\"What's the ending of the book?\"":
            $ point("morgan", 1)
            mo "I don't know yet. I'm saving it. I want to read it somewhere that matters."

    if "morgan_lied" in flags:
        mo "You lied to me, by the way. Earlier."
        p "Did I?"
        mo "Your lock screen. A brunette in a sunflower dress, laughing. You've looked at her eleven times since the gate."
        menu:
            "\"Her name's Klara. She's waiting for me in Lisbon. I lied because I wanted you to keep talking to me.\"" (good=True):
                $ point("morgan", 3)
                $ flags.discard("morgan_lied")
                $ flags.add("morgan_knows")
                mo "There. Was that so hard?"
                p "Honestly? Yes."
                mo "Good. It should be."
            "\"That's my sister.\"":
                $ point("morgan", 0)
                mo "You look at your sister like that? Get off my terrace."
                $ mistake("morgan")
                if closed("morgan"):
                    sd "She flicks the cigarette into the snow and walks back inside without looking at him."
                    return
    else:
        mo "Does she know? Klara? That you're 'not a very good boyfriend'?"
        menu:
            "\"She knows I'm late. To everything.\"":
                $ point("morgan", 1)
                mo "That's not what I asked."
                th "No. It isn't."
            "\"No.\"" (good=True):
                $ point("morgan", 3)
                mo "Thank you. That's the first one-word answer anyone's given me all year."
            "\"Can we not talk about her?\"":
                $ point("morgan", 1)
                mo "We can not talk about her. She'll still be there, though. In your pocket. Buzzing."

    sd "She turns her back to the fence. The heat lamp paints one side of her face orange, the other side the blue of the runway lights."
    mo "So. Do you want to kiss me, or do you want to stand here and feel bad about it? You can do both. People mostly do both."
    menu:
        "\"Can I kiss you?\"" (good=True):
            $ point("morgan", 3)
            mo "You asked."
            mo "Yes. Obviously yes. I've been waiting for you to ask since chapter nineteen."
        "Kiss her.":
            $ point("morgan", 1)
            sd "He leans in. She stops him with one finger on his chest, a silver ring cold through his shirt."
            mo "Ask."
            p "Can I kiss you?"
            mo "Better. Yes."
        "Make a joke about vampires.":
            $ point("morgan", 1)
            mo "Wow. Okay. Yes, I've heard it. Bite me, your grace. Ha ha."
            mo "...Ask me properly and I'll forget you said that."
            p "Can I kiss you?"
            mo "Yes."

    cg "Snow on her eyelashes. She pulls him down by his scarf, and her mouth is cold for exactly one second. Then it isn't."
    cg "Clove and black lipstick. Her rings in his hair. His hands inside her coat, at her waist, and she presses them there with her own, like she's showing him where they're allowed."
    menu:
        "Let her lead." (good=True):
            $ point("morgan", 3)
            cg "She kisses slowly, like she's reading him, one line at a time. He lets her read."
        "Pull her closer.":
            $ point("morgan", 1)
            cg "He pulls her closer and she bites his lip, just enough, and he stops trying to hurry."
    sd "When they break apart she looks at his mouth and laughs, low."
    mo "You're wearing my lipstick. It's on your collar too. You look like you lost a fight with a goth."
    $ mark("lipstick")
    menu:
        "\"Worth it.\"":
            $ point("morgan", 1)
            mo "Say that to Klara at arrivals."
        "\"Is it coming off?\"":
            $ point("morgan", 1)
            mo "Not without a fight. It's made for funerals. It doesn't move when people cry on it."
        "Touch the collar. Leave it there.":
            $ point("morgan", 1)
            sd "He doesn't try to rub it off. She notices that. She notices everything."
    mo "There's a wing on the far side, pier C. Gate C30. Closed for the night, no cameras that work, no lights, and the best view of the runway in this whole airport. I go there when I can't take the people."
    mo "I'll text you when. If you're still interested. Bring nothing."
    $ set_stage("morgan", 2)
    th "On the map, Gate C30 is open to me now. Somehow."
    return


label morgan_3:
    scene bg_gate_c30 with dissolve
    sd "Gate C30. Rows of empty seats in the dark, the green glow of an exit sign, snow lit up by the runway beyond the glass. Every few minutes a plane's landing lights sweep across the ceiling."
    $ shot("mid")
    sd "She's sitting on the floor against the window with her coat open and her phone torch under a red scarf, so the whole corner glows the colour of a dark room."
    mo "You came. Through the security tape and everything."
    if "loved_gift_morgan" in flags:
        sd "The black rose is still in her buttonhole, a little crushed now. She sees him notice and doesn't move it."
    if rdv_tries["morgan"] >= 2:
        mo "The second time. I nearly didn't come back myself. Turns out I'm bad at giving up. Don't tell anyone."
    menu:
        "\"You said bring nothing.\"":
            $ point("morgan", 1)
            mo "I meant a gift. Not your conscience. But that works too."
        "\"I brought chips.\"":
            $ point("morgan", 1)
            mo "...From the food court? You absolute romantic. Give them here."
            sd "She eats one. Then three. Then she hides the bag behind her back like he might take it away."
        "Sit down next to her without a word." (good=True):
            $ point("morgan", 3)
            sd "He sits. She shifts the red scarf so the light falls on both of them, which is as close to 'welcome' as she gets."
    sd "Out on the runway, a de-icing truck blows pink steam across the wing of a plane that isn't his."
    mo "Do you know what I like about this gate? It's a place for leaving, and nobody's leaving from it. It's like a church on a Tuesday."
    menu:
        "\"Do you go to church?\"":
            $ point("morgan", 1)
            mo "Only for work. I sit at the back. The dead like to know someone from the shop's there."
        "\"It's peaceful.\"":
            $ point("morgan", 1)
            mo "It's empty. Peaceful is what people call empty when they're not scared of it."
        "Look out at the runway with her." (good=True):
            $ point("morgan", 3)
            sd "They watch a plane land, its lights swinging across the empty seats and over them and away. She leans into his shoulder for the length of it."
    if "morgan_book" in flags:
        mo "I finished chapter nineteen. He forgave her. Then she bit him. It was very healthy."
        menu:
            "\"Did they get married?\"":
                $ point("morgan", 1)
                mo "I don't know yet. I stopped. I wanted to save the ending for something."
            "\"You stopped, didn't you. Before the end.\"" (good=True):
                $ point("morgan", 3)
                mo "...Yes. How did you know?"
                menu:
                    "\"You said you were saving it.\"" (good=True):
                        $ point("morgan", 3)
                    "\"Lucky guess.\"":
                        $ point("morgan", 1)
                        mo "No, it wasn't."
                mo "You listen. That's so much worse than being charming. I can't defend against it."
    mo "Can I tell you a weird thing? I've done my own funeral make-up plan. It's in a drawer. Very specific. Purple, not black. Everyone will expect black."
    menu:
        "\"What else is in the plan?\"" (good=True):
            $ point("morgan", 3)
            mo "No hymns. One song, the one my dad used to sing badly in the car. And no one's allowed to say 'she's in a better place.' I'll be in a box. It's not a better place. It's a box."
            mo "And someone has to read the last chapter of whatever I was reading. Out loud. Even if it's filthy."
            menu:
                "\"Especially if it's filthy.\"" (good=True):
                    $ point("morgan", 3)
                    mo "Especially if it's filthy. You get it."
                "\"I'll do the voices.\"":
                    $ point("morgan", 2)
                    mo "{dir}(a laugh she didn't plan){/dir} You'd better."
        "\"That's the most goth thing I've ever heard.\"":
            $ point("morgan", 1)
            mo "Thank you. I've been working on it since I was fourteen."
        "\"Can we not talk about funerals right now?\"":
            $ point("morgan", 1)
            mo "Fair. I forget not everyone finds it relaxing."

    mo "I want to. I want you to know that before anything happens. I'm not doing this because I'm sad, or because it's New Year's. I want to."
    mo "And I want to hear you say it. Out loud. I like hearing it."
    menu:
        "\"I want to. Yes.\"":
            $ point("morgan", 1)
            mo "Good."
        "\"I want to. And I'm sorry about Klara, even though she isn't here.\"" if "morgan_knows" in flags:
            $ point("morgan", 2)
            mo "So am I, a bit. She's not my problem tonight. You are."
    mo "If either of us says stop, we stop. No questions, no sulking."
    menu:
        "\"Deal.\"":
            pass
        "\"Same rule for you.\"":
            mo "That's what 'either of us' means. But yes. Deal."
    call klara_interrupt("morgan")

    cg "Her coat spread across the row of seats like a black wing. She takes off her rings one by one and drops them into his shirt pocket. \"Hold these. They're cold.\""
    menu:
        "\"I'll keep them warm.\"":
            $ point("morgan", 1)
            mo "Don't be sweet. I'll lose my nerve."
        "Count them as she drops them in.":
            $ point("morgan", 1)
            sd "Nine. He says nine. She says nine, like a password, and kisses him."
    cg "She leads, slow, deliberate, the way she does everything. The landing lights sweep over them and away, and in between it's only the red glow and her breath against his ear."
    menu:
        "Follow her pace" (good=True):
            $ point("morgan", 3)
            mo "{dir}(a whisper){/dir} Good. Slow. We've got until the snow stops."
        "\"You're shaking.\"":
            $ point("morgan", 2)
            mo "It's cold. Shut up. It's not the cold."
    call guard_round("morgan")
    cg "The snow outside. Her heel hooked behind his knee. Her laugh when the security tape behind them flaps in the draught and they both freeze, then don't care."
    menu:
        "Hold her tighter" (good=True):
            $ point("morgan", 3)
            sd "She stops caring about the tape, the pier, the year."
        "Laugh with her":
            $ point("morgan", 2)
            mo "Don't. Don't laugh, I'll— {dir}(she does){/dir}"
    cg "After. Her head on his chest, her black lipstick everywhere it was never supposed to be, a plane taking off over them, its lights crossing the ceiling like a slow, bright comet."

    mo "That's the first time New Year's has felt honest."
    menu:
        "\"It's not even midnight.\"":
            $ point("morgan", 1)
            mo "That's why."
        "\"For me too.\"":
            $ point("morgan", 1)
            mo "Liar. But a nice one. I'll allow it for an hour."
        "Say nothing. Hold her.":
            $ point("morgan", 1)
            sd "He doesn't say anything. She seems to think that's the right answer. She doesn't move for a long time."
    sd "She fixes her lipstick in the dark window, using her reflection as a mirror, and drops her rings back on one by one. She counts them. One is missing. He finds it in his pocket and puts it on her finger himself, and she lets him, and neither of them says anything about it."
    mo "Happy New Year, liar."
    $ mark("lipstick")
    $ set_stage("morgan", 3)
    return


## Chats: she's here, but nothing new can happen right now. Each one is worth a point once per stage (chat in
## script.rpy), and most have a question of their own.
label morgan_chat_0:
    sd "Morgan sits at the gate with her headphones on and her boots on her suitcase. Whatever the moment was, it went past."
    mo "We had a window. You didn't use it. That's fine. Most people don't."
    return

## Between meeting her and the terrace (stage 1). At the gate it's late, and the terrace is over.
label morgan_chat_1:
    if here == "gate_b12" and clock >= 22 * 60:
        mo "You again."
        mo "I waited on the terrace. Not long. Long enough to finish a cigarette I didn't want."
        menu:
            "\"I'm sorry. I didn't think you'd wait.\"":
                $ point("morgan", 1)
                mo "I didn't. Not really. I just stood there longer than the cigarette."
            "\"Next time.\"":
                $ point("morgan", 1)
                mo "There's no next time. It's New Year's. Everything's last time."
    elif "morgan_c1a" not in flags:
        $ flags.add("morgan_c1a")
        sd "Morgan, still on chapter nineteen."
        mo "He's just bitten her. Consensually. There was a whole page about consent. I was very moved."
        menu:
            "\"Read me a bit.\"" (good=True):
                $ point("morgan", 3)
                sd "She looks at him over the book for a long time. Then she reads him one paragraph, very flat, no expression at all, about a duke unlacing something. It's the most erotic thing he's heard all year, purely because of the delivery."
                mo "That's all you get."
            "\"Sounds healthy.\"":
                $ point("morgan", 1)
                mo "It's fiction. Fiction is where healthy goes to die."
            "\"Is that the kind of thing you like?\" (flirt)":
                $ point("morgan", 0)
                mo "I like it on paper. Paper doesn't text you at three in the morning."
        mo "When the weather's right, I'll text you. That's the weather report."
    elif "morgan_c1b" not in flags:
        $ flags.add("morgan_c1b")
        sd "Morgan is watching the old woman with the knitting, a few seats away, who has fallen asleep with the needles still in her hands. She has followed Morgan round the terminal all evening, or Morgan has followed her."
        mo "She's been knitting the same scarf since five o'clock. It's three metres long. I think it's for someone tall. Or someone she misses a lot."
        mo "Sit. Don't talk. I like it when people can sit without talking."
        menu:
            "Sit. Don't talk." (good=True):
                $ point("morgan", 3)
                sd "He sits. They don't talk. It's the nicest ten minutes he's had since the board went red."
            "Sit, and whisper: \"Is this the talking or the not talking?\"":
                $ point("morgan", 1)
                mo "This was the not talking. You ruined it. Start again."
                sd "They start again. The second time works."
    elif "morgan_c1c" not in flags:
        $ flags.add("morgan_c1c")
        sd "Morgan is doing someone's make-up. Her own hand's. She's painting tiny black crescents on her fingernails with a pen, very precisely."
        mo "Moons. One phase per finger. I get bored at airports."
        menu:
            "Hold out your hand." (good=True):
                $ point("morgan", 3)
                sd "She looks at his hand. Then she takes it, without a word, and draws a tiny new moon on his thumbnail."
                mo "That's the one where you can't see anything. It suits you."
            "\"Can you do a skull?\"":
                $ point("morgan", 1)
                mo "I can do a skull. I won't. Skulls are for amateurs."
            "\"They're beautiful.\"":
                $ point("morgan", 1)
                mo "They're pen. Calm down."
    else:
        mo "I like that you're not trying too hard. Don't start now."
    return

## Between the terrace and C30 (stage 2).
label morgan_chat_2:
    if "morgan_locked" in flags:
        if "morgan_locked_said" not in flags:
            $ flags.add("morgan_locked_said")
            sd "Morgan looks up from her book, then down at his shoes, then up again."
            mo "Chains on C30. Brand-new ones. You're very memorable to security."
            mo "The plane's a closed space too, technically. I'm only saying."
        else:
            sd "Morgan turns a page. The corner of her mouth moves, once."
        return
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
            "\"I'm sorry. I got stuck. No excuse.\"" (good=True):
                $ point("morgan", 3)
                mo "No excuse. Good. Excuses are lies with better posture."
                mo "Check your phone. I don't do this three times."
            "\"Something came up.\"":
                $ point("morgan", 1)
                mo "Something. Or someone. You don't have to tell me which. I can smell it either way."
                mo "The time's on your phone. Last one."
            "Say nothing. Sit down next to her.":
                $ point("morgan", 2)
                sd "He sits. After a minute she tilts her head onto his shoulder, very briefly, like it was an accident."
                mo "That's the right answer, by the way. I'm not going to tell you why."
        return
    if here == "gate_b12":
        mo "Your collar's still black. You should do something about that. Or don't. I'm not your conscience."
    elif "morgan_c2a" not in flags:
        $ flags.add("morgan_c2a")
        sd "Morgan, with snow still melting in her hair from the terrace."
        mo "Gate C30. Check your phone. I don't say things twice. I'm saying it twice."
        menu:
            "\"I'll be there.\"" (good=True):
                $ point("morgan", 3)
                mo "Don't promise. Just be there. Promises are what people say at gates."
            "\"Are you nervous?\"":
                $ point("morgan", 1)
                mo "I do make-up on corpses. Nothing makes me nervous."
                sd "She says it a little too fast."
            "\"Can't we go now?\" (flirt)":
                $ point("morgan", 0)
                mo "No. Things take the time they take. That's the first thing the dead teach you."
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
        menu:
            "\"How do you do that?\"":
                $ point("morgan", 1)
                mo "Practice. You stare at enough endings, you start to see them coming."
            "\"What do you see for us?\"" (good=True):
                $ point("morgan", 3)
                mo "Delayed. Not cancelled."
                sd "She doesn't look at him when she says it."
    else:
        mo "You keep finding me. That's either romantic or a security concern."
    return

label morgan_chat_3:
    if "morgan_c3a" not in flags:
        $ flags.add("morgan_c3a")
        sd "Morgan, back in her armchair posture on whatever seat she's found, a new chapter."
        mo "Don't look at me like that in front of everyone. People will think we're in love. Which would be tragic. For them."
        menu:
            "Look at the floor instead.":
                $ point("morgan", 1)
                mo "Better. Very convincing. Like a man at a bus stop."
            "Keep looking.":
                $ point("morgan", 1)
                sd "She holds the book up between them like a wall. Behind it, he can hear her smiling. It is possible to hear Morgan smile. It's very quiet."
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

label stay_morgan:
    scene bg_gate_c30 with fade
    play sound "audio/sfx/ping.ogg"
    pa "This is the final call for AW 318 to Lisbon. Gate B12 is now closing."
    sd "Neither of them moves."
    sd "At 23:40 the plane they should both be on rolls past the window, slow, lit up, and lifts into the snow."
    mo "You missed your flight."
    menu:
        "\"So did you.\"":
            mo "I was always going to."
        "\"I didn't miss it. I let it go.\"":
            mo "{dir}(a long look){/dir} That's worse. That's much worse. I like it. I was always going to let it go too."
        "Watch the plane until it's gone":
            sd "He watches it until it's a light, then a guess, then nothing."
            mo "So did I. I was always going to."
    mo "I hate Hugo. I hate boats. I hate Lisbon in winter. I was looking for a reason."
    $ clock = 24 * 60
    sd "Midnight. Far off over the city, fireworks go up behind the snow, soft and blurred, like someone else's party seen through a window."
    mo "Happy New Year."
    menu:
        "\"Happy New Year, Morgan.\"":
            pass
        "Kiss her":
            sd "She lets him. Then she kisses him back, properly, like she's signing something."
        "\"Don't make it a thing?\"":
            mo "{dir}(nearly a smile){/dir} It's a thing. Shut up."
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
