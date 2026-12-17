## Kiki Moreira, 25. Streamer (kikiboom), pastel, loud, warm, sharper than she lets on, and a grown woman who
## will mention her mortgage. She moves around the terminal (food court, Duty Free, café, bar, the gate; SCHEDULES
## in state.rpy). You can meet her anywhere; the kiss happens live on stream at the café (from 19:00); then she
## texts you a time at the closed Pop Con booth, behind the cosplay curtain. Being on her stream is how Klara's little sister finds you.
##
## What she likes: honesty, being a dork with her, saying things properly. Smooth lines make her roll her eyes
## (no harm done, no point either). Treating her like a kid, or like content, costs you.
## The chats between her scenes change each time you come back (kiki_c1a, kiki_c1b, ...).

label kiki_1:
    if here != "food_court":
        jump kiki_1_elsewhere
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
            $ flags.add("kiki_bubbles")
            $ point("kiki")
            $ spend(10)
        "\"You know these are rigged to pay out once every few hundred goes?\"":
            ki_q "Yes! I know! That's the whole point! It's gambling for people who like plushies!"
            ki_q "...Okay that came out sad."
            sd "She tries once more. The claw drops, wobbles, and by some miracle hooks the axolotl by its gills. It drops down the chute."
            ki_q "Oh. Oh! Science was wrong! You were wrong!"
            p "I'm happy to be wrong."
            ki_q "You're happy to be wrong. Write that down. That's rare in a man."
            $ flags.add("kiki_bubbles")
        "\"Aren't you a bit old for stuffed animals?\"":
            ki_q "Aren't you a bit old to be rude to strangers in food courts?"
            sd "She turns back to the machine and wins the axolotl on the very next go, purely out of spite."
            ki_q "See? Old enough to do it myself."
            $ flags.add("kiki_bubbles")
            $ mistake("kiki")
    jump kiki_1_after

## Anywhere but the food court: she's already won him.
label kiki_1_elsewhere:
    $ flags.add("kiki_bubbles")
    if here == "duty_free":
        sd "Duty Free, the make-up counter. A girl in a pink puffer jacket is testing lip glosses on the back of her hand in a neat row, like a paint chart. A pink axolotl plush watches from under her arm."
    elif here == "cafe":
        sd "Café Bean There. A girl in a pink puffer jacket is setting up a ring light on a corner table, a pink axolotl plush propped against the sugar like a tiny producer."
    elif here == "bar":
        sd "The Runway Bar. A girl in a pink puffer jacket sits at the end of the counter with a pink cocktail she clearly ordered for the colour, a pink axolotl plush on the stool next to her."
    else:
        sd "Gate B12. A girl in a pink puffer jacket is sitting cross-legged on the floor by the only working socket, a pink axolotl plush in her lap, her phone charging on 3%%."
    sd "Her phone is on a little tripod, filming nothing in particular. She catches him looking and holds up the axolotl like a police badge."
    ki_q "This is Señor Bubbles. I won him from the claw machine in the food court. It took forty euros. He was worth every cent and I will fight anyone who says otherwise."
    menu:
        "\"He looks like he's worth more.\"":
            ki_q "RIGHT? Thank you. Finally, a man of taste."
            $ point("kiki")
        "\"Forty euros? You know those machines are rigged?\"":
            ki_q "Yes! I know! That's the whole point! It's gambling for people who like plushies!"
            ki_q "...Okay, that came out sad."
        "\"Aren't you a bit old for stuffed animals?\"":
            ki_q "Aren't you a bit old to be rude to strangers in airports?"
            sd "She turns Señor Bubbles to face away from him, to protect him."
            $ mistake("kiki")

label kiki_1_after:
    sd "She hugs the axolotl to her chest and looks at him over its head, properly, for the first time. Lilac hair in two buns, glitter on her cheekbones, a pink puffer jacket that could survive the Arctic."
    ki "I'm Kiki. Kiki Moreira. Kikiboom, if you're terminally online."
    call show_profile("kiki")
    p "[player_name]. Not online at all, apparently."
    ki "That's okay. That's honestly kind of hot. A man with no notifications."
    if here == "food_court":
        ki "Sit. Sit with me. I bought noodles and then I got distracted by Señor Bubbles and now they're cold, and cold noodles are better shared. That's a fact."
        sd "A plastic table between a burger place and a sushi counter with three sad salmon rolls going round and round. She pushes the noodles into the middle and hands him the second fork like it's a formality."
    else:
        ki "Sit. Sit with me. I bought way too many snacks for the stream and I can't be seen eating all of them, it's bad for the brand."
        sd "She clears a space and pushes a bag of gummy sharks into the middle, and holds it open for him like it's a formality."
    ki "So. What do you do? And don't say 'this and that.' Men who say 'this and that' are either spies or unemployed."
    menu:
        "\"I sell booking software. To dentists.\"":
            ki "To... dentists."
            p "Appointments, reminders, the little text that says 'see you Tuesday.' That's me."
            ki "Okay, that's the least sexy job I have ever heard in my life."
            ki "I love it. Say it again but slower."
            p "I sell... booking software..."
            ki "Stop, stop, I'm going to choke on a noodle."
            $ flags.add("kiki_dentist")
            $ point("kiki")
        "\"I'm in tech.\" (smooth)":
            ki "Mmm. 'In tech.' That's what the guys who wear vests over their shirts say."
            p "I'm not wearing a vest."
            ki "Spiritually you are."
            sd "She narrows her eyes at him until he cracks."
            p "Booking software. For dentists."
            ki "THERE it is. See? Honesty. It suits you."
            $ flags.add("kiki_dentist")
        "\"Whatever you want me to do.\" (bold)":
            ki "Oh, wow. Okay. Straight in, no seatbelt."
            ki "I want you to finish these noodles. That's what I want you to do. For now."
            sd "She says 'for now' into her drink, and doesn't look at him while she says it, which is somehow louder."

    ki "My turn. I talk to the internet for a living. Four hundred and ten thousand people, which sounds huge until you realise most of them are watching at three in the morning in their underwear."
    ki "I play games, I build costumes, I scream when things jump out at me. People pay me to scream. It's a real job. I have an accountant. I keep saying I have an accountant because my mum still doesn't believe it."
    ki "I'm hosting the New Year's panel at Pop Con in Lisbon. At ten. In a costume that took me four months. Which is currently in a suitcase in the hold of a plane in Frankfurt, so, that's going great."
    ki "Wait, you're on the Lisbon one too, right? AW 318? I saw you at B12 looking tragic at the board. We're delay buddies. That's a real thing. I just made it real."
    menu:
        "\"Four months? Show me.\"":
            sd "She has the phone out before he finishes the sentence. Photo after photo: foam armour being cut on a kitchen floor, a helmet with tiny lights in it, her in safety goggles with a hot-glue gun, grinning."
            ki "Captain Starfruit. She's mine, I made her up. She's a space pirate who only steals things that are lonely."
            p "That's... actually lovely."
            ki "Right? Nobody ever says that. Everybody just says 'is that comfortable.' It's not. It's not comfortable. It's art."
            $ point("kiki")
        "\"They'll find the suitcase. Probably.\"":
            ki "'Probably.' Wow. You'd be terrible at hospitals."
            ki "No, you're right. Probably. And if not, I'll host the panel in this jacket and tell everyone it's a bold choice."
        "\"You could just go as yourself.\" (smooth)":
            ki "Ugh. That's such a line."
            ki "...It's a good line. I'm annoyed that it worked a little bit."

    ki "You've got boyfriend energy, you know. Like, a guy who has a girlfriend and is being very normal about it."
    menu:
        "\"I do. She's in Lisbon.\"":
            $ flags.add("kiki_knows")
            ki "Oh. Okay. Thanks for saying it. Most guys wait till they've already, like, bought me a drink."
            ki "That's, um. Noted. I'm noting it."
            sd "She fiddles with Señor Bubbles' gills for a long time."
            ki "Is she nice?"
            p "She's very nice."
            ki "Yeah. That's the worst answer. Okay. I'm still glad you sat down."
        "\"Single. Very, very single.\"":
            $ flags.add("kiki_lied")
            ki "Huh. My boyfriend-energy radar is usually so good. It's broken. Señor Bubbles broke it."
            $ point("kiki")

    sd "Her phone buzzes against the table. Then again. Then it doesn't stop."
    ki "That's chat. They know I'm at an airport, they think I'm doing a bit. I'm always doing a bit. I don't know how to not do a bit."
    ki "I'm going live from the café later. 'Stuck at the airport on New Year's,' very relatable content. You could be my mysterious stranger cameo. I'll text you when."
    ki "You don't have to. Unless you want to. I'm just saying the café is a place that exists."
    menu:
        "\"I'll be there.\"":
            ki "Okay. Cool. Cool cool cool. Very normal reaction from me, everybody."
        "\"I'll think about it.\" (smooth)":
            ki "Think fast. It's a short evening."
    sd "She tucks Señor Bubbles under her arm like a rescued cat, waves with the other hand, and walks into a bin on the way out. She apologises to the bin."
    $ set_stage("kiki", 1)
    return


label kiki_2:
    scene bg_cafe with dissolve
    $ play_theme("kiki")
    sd "Café Bean There. Kiki has taken over a corner table with a ring light the size of a dinner plate and Señor Bubbles propped against the sugar."
    if "kiki_bubbles" not in flags:
        sd "There's an empty space where a plush would go. She has put a napkin there with a face drawn on it."
    ki "Chat, chat, CHAT. This is him. The guy. The Señor Bubbles guy."
    chat "WHO IS HE 👀 / kiki has a husband now / he looks like he sells something to dentists"
    if "kiki_dentist" in flags:
        ki "He DOES. Chat, he does. He sells booking software to dentists. I'm not joking. Tell them."
        p "I sell booking software to dentists."
        chat "😭😭😭 / the most normal man alive / i would let him book me"
        ki "Chat. Behave."
    else:
        th "How."
    ki "Okay, sit. You're the guest. Guests get the good chair. The good chair is the one that doesn't wobble, I tested all of them."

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

    ki "Round two. Would you rather be stuck here till New Year's Day, or get to Lisbon on time but with no luggage, ever again, for the rest of your life?"
    p "Is there a third option?"
    ki "There's never a third option. That's the whole genre."
    p "Stuck here, then."
    ki "Interesting. Chat, he wants to stay. Why do you want to stay?"
    menu:
        "\"The company's good.\"":
            ki "Stop it."
            chat "HE SAID THE COMPANY 😳 / kiki your face / the company is KIKI"
            ki "My face is fine! My face is normal! It's the ring light!"
            $ point("kiki")
        "\"I'm scared of losing my luggage. It has my good socks in it.\"":
            ki "Oh, that's real. That's so real. Chat, respect the socks."
            chat "respect the socks 🫡 / sock king / ok he's funny"
            $ point("kiki")
        "\"Content.\"":
            ki "...Wow. Okay. That's my line, actually. That's literally my line."
            chat "he's using you for content kiki 💀 / RED FLAG / lmaooo"
            ki "Chat's right. That was a red flag. You can stay, but you're on probation."

    ki "Okay, final segment. Chat's been asking for this all night, so. The Boyfriend Test."
    p "The what?"
    ki "It's a format! It's not about you! It's three questions, chat votes, and if you pass you get a sticker."
    sd "She holds up a sheet of stickers. They're little gold stars. She's not joking."
    ki "Question one. It's three in the morning and I'm hungry. What do you do?"
    menu:
        "\"Make you toast. Cut diagonally.\"":
            ki "DIAGONALLY. Chat. CHAT."
            chat "diagonal toast is a love language / PASS / marry him"
            $ point("kiki")
        "\"Order whatever you want and pretend I wasn't asleep.\"":
            ki "Generous. Slightly sad. Chat?"
            chat "pass i guess / he's tired kiki let him sleep / ok"
        "\"Tell you to go back to sleep.\"":
            ki "Wrong! Wrong answer! The buzzer! Bzzzzt!"
            chat "FAIL / he's never been hungry at 3am in his life / boo 🍅"
    ki "Question two. I've been on stream for nine hours and I'm being weird and loud and I can't stop. What do you say?"
    menu:
        "Nothing. Bring her water and sit with her.":
            sd "Kiki doesn't say anything for a second. Then she looks at the camera."
            ki "Okay that one's actually correct. That's annoyingly correct."
            chat "oh he GETS it / that's the one / kiki is quiet. kiki is never quiet."
            $ point("kiki")
        "\"Take a break, babe.\"":
            ki "Close. Good instinct. 'Babe' was a choice."
            chat "the babe 😳 / pass / he called her babe on stream LMAO"
        "\"Maybe tone it down a bit?\"":
            ki "Oof. Yeah. No. People say that to me a lot."
            sd "She laughs. It sounds fine. It's not quite fine."
            $ mistake("kiki")
    ki "Last one. Final question. For the sticker."
    ki "Do you think I'm pretty?"
    sd "She says it like a joke, to the camera, with a finger gun. Her ears go pink anyway."
    menu:
        "\"I think you're gorgeous. And you know it.\"":
            ki "I don't, actually! But thank you! Chat, sticker. He gets the sticker."
            sd "She peels off a gold star and sticks it to the middle of his forehead, very carefully, with her tongue between her teeth."
            chat "STICKER / he got the sticker / I've never gotten the sticker"
            $ point("kiki")
        "\"You're very pretty when you're not doing a bit.\"":
            ki "...Rude. Correct, but rude."
            ki "Fine. He gets the sticker. Chat, don't tell anyone I got shy."
            sd "She sticks the gold star on him, crooked, without quite looking at him."
            chat "KIKI GOT SHY / screenshot / we will tell everyone"
            $ point("kiki")
        "\"I'm not answering that on camera.\"":
            ki "Smart. Cowardly, but smart. Half a sticker."
            sd "She tears a gold star in half and sticks the half to his collar."

    if "on_stream" in flags:
        chat "marta.lx: wait. who is that guy / marta.lx: no nvm"
        th "Somebody called marta.lx. Probably nobody."

    ki "Okay chat, I'm going to go be a normal person for twenty minutes. Drink water. Love you. Bye bye bye."
    sd "The ring light goes off. Without it the corner is suddenly small and warm, and she's suddenly a little bit shy."
    ki "Sorry. I get loud on camera. It's like a costume."
    p "I liked the costume."
    ki "Yeah? What about when it's off?"
    sd "She pulls her knees up onto the chair and wraps her arms round them. Without the ring light she looks younger and older at the same time: tired eyes, a chipped nail, a girl who has been talking for an hour to people she can't see."
    ki "Can I tell you something not for chat?"
    p "Sure."
    ki "I really like this part. After the stream. When it's quiet and somebody's still here."
    ki "Usually nobody's still here. Usually it's just me and the ring light and a sandwich."
    if "kiki_knows" in flags:
        ki "I know you've got someone. I'm a grown-up. I'm not asking you to explain anything to me. I'm asking if you want to kiss me."
    else:
        ki "So. Mister Very Very Single. Do you want to kiss me, or do I have to make it a segment?"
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
    cg "She climbs half onto his lap in the narrow booth, knees either side of his leg, and the giggling stops. Her fingers in his hair. A small surprised sound against his mouth, like she didn't expect to mean it this much."
    sd "The barista coughs. Twice. The second time on purpose."
    barista "We close the tables at nine. Just so you know."
    sd "She pulls back and looks at him, then bursts out laughing."
    ki "Oh no. You're sparkly. You're SO sparkly. That's not coming off. That's eco glitter, it's biodegradable, it's also forever."
    $ mark("glitter")
    ki "And you still have the sticker on. You had a gold star on your face this whole time. I kissed a man with a gold star on his face."
    p "Did you mind?"
    ki "Honestly? Best kiss I've had this year. And this year has like three hours left, so that's not even a joke. It's statistics."
    ki "So. You know the Pop Con booth down by pier C? The one with the cardboard robots? It's shut for the night. The guy who runs it is my friend Duarte, and Duarte texted me the code for the padlock so I could leave my ring light there."
    ki "There's a changing cubicle at the back. For cosplayers. It has a curtain, and a mirror, and a beanbag the size of a car."
    ki "I'll text you a time. That's information. Just information. Do with it what you want."
    $ set_stage("kiki", 2)
    th "On the map, the Pop Con booth is open to me now. Through the back."
    return


label kiki_3:
    scene bg_popcon with dissolve
    sd "The Pop Con booth, after hours. Cardboard robots, a rack of foam swords, a neon sign that says SEE YOU IN LISBON in pink script. The rope across the front sags. The padlock hangs open."
    sd "At the back, a black curtain with a note pinned to it: {i}Cosplay changing. KNOCK!!{/i} From behind it, a whisper."
    ki "Knock. You have to knock. It says knock."
    sd "He knocks on the curtain. It makes no sound at all. She giggles anyway and pulls him in."
    if rdv_tries["kiki"] >= 2:
        ki "You came!! The second time! Señor Bubbles owes me five euros. He bet against you. He's very cynical for an axolotl."
    sd "The cubicle: a full-length mirror with lightbulbs round it, a clothes rail of spare costume pieces, a beanbag the size of a small car, and Señor Bubbles sitting on a stool like a chaperone. Kiki is cross-legged on the beanbag in her socks."
    if "kiki_bubbles" not in flags:
        sd "The napkin with the face drawn on it is propped on the stool, like a guest of honour."
    ki "Mind the sword. MIND THE— okay. Okay. Are you alive?"
    p "That's the third time I've hit something today."
    ki "Third? Who else made you hit things?"
    sd "The neon sign outside buzzes and goes a deeper pink. Through the gap in the curtain they can see a slice of the concourse: a cleaner's trolley, a closed shutter, nobody."
    sd "Behind the curtain it's warm and close and very quiet, the airport reduced to a hum. Her socks have little strawberries on them. Her phone is face down on the beanbag, and for once it's not lighting up."

    ki "I turned off notifications. First time in like, two years. My manager is going to think I died."
    ki "Can I ask you something weird?"
    p "Weirder than the boyfriend test?"
    ki "Way less weird. Do you ever feel like you're performing all the time? Even when nobody's watching? Like there's a little ring light in your head?"
    menu:
        "\"All the time. Especially lately.\"":
            ki "Yeah. You have that look. Like a guy who says 'I'm good' a lot."
            p "I say 'I'm good' a lot."
            ki "Me too. 'I'm good, chat!' Every day. Even the days I'm not."
            sd "She leans her head on his shoulder in the small purple dark."
            ki "You don't have to be good in here. That's the curtain rule. I just made it up."
            $ point("kiki")
        "\"No. I'm exactly like this.\"":
            ki "Liar. Nobody's exactly like this. Not even me."
            ki "...That's okay. You can tell me later. Or never."
        "\"Is that why you do the bits?\"":
            ki "Ugh. Yes. Obviously. Don't psychoanalyse me in a changing room. That's a second-date thing."
            ki "This is a second date, isn't it. The café was the first. Oh no. We're moving so fast."

    if "kiki_lied" in flags:
        play sound "audio/sfx/buzz.ogg"
        sd "His phone lights up on the beanbag between them. KLARA ❤: where are you?? 💛"
        ki "...Who's Klara with a heart?"
        menu:
            "\"My girlfriend. I lied to you at the claw machine. I'm sorry.\"":
                $ flags.discard("kiki_lied")
                $ flags.add("kiki_knows")
                sd "She's quiet for a long time. Outside, the neon sign buzzes."
                ki "That sucks. That really sucks, actually."
                ki "I'm a grown woman. I still want this. I just want you to know that I hate that you lied, and I'm choosing this anyway, and that's mine, not yours."
                p "Okay."
                ki "Okay."
            "\"My sister.\"":
                ki "Your sister signs off with a yellow heart."
                ki "Get out of my cubicle."
                $ mistake("kiki")
                $ mistake("kiki")
                sd "He gets out of her cubicle. He walks into the foam swords on the way."
                return
    elif "kiki_knows" in flags:
        play sound "audio/sfx/buzz.ogg"
        sd "His phone lights up on the beanbag between them. KLARA ❤: where are you?? 💛"
        ki "Turn it over. Tonight she's your problem, not mine."
        sd "He turns it over."
        ki "I'm not going to ask about her. I just want to say one thing, and then I'm done."
        ki "I'm not a story you tell later. Like, 'oh, this girl at the airport.' If you're in here, you're in here."
        menu:
            "\"I'm in here.\"":
                ki "Okay. Good."
                $ point("kiki")
            "\"You're already the best part of this airport.\" (smooth)":
                ki "That's a low bar. There's a sushi conveyor with three salmon rolls on it."
                ki "...But okay. I'll take it."

    ki "I want to. Like, really. Do you? Say it properly. I'm a 'say it properly' girl."
    menu:
        "\"I want to. I've wanted to since Señor Bubbles.\"" if "kiki_bubbles" in flags:
            ki "Oh my god. That's the most romantic thing anyone's ever said to me and it's about an axolotl."
            $ point("kiki")
        "\"I want to. I've wanted to since the noodles.\"" if "kiki_bubbles" not in flags:
            ki "The cold noodles? That's so specific. That's so romantic. Okay."
            $ point("kiki")
        "\"Yes. I want to.\"":
            ki "Good. Me too."
    ki "If I say pineapple, we stop. Pineapple's my word."
    p "Why pineapple?"
    ki "Because nobody's ever said it by accident in bed. Think about it."
    p "...That's actually very smart."
    ki "I'm very smart! Everybody forgets because of the buns!"
    call klara_interrupt("kiki")

    cg "The pink neon through the curtain. Her hair coming loose from the buns one pin at a time; she drops each pin on the stool next to Señor Bubbles, who watches, betrayed."
    cg "Her puffer jacket, which takes about a minute to get out of, and which she narrates the whole way: \"there's a zip under the zip, I'm so sorry, this is a fortress, I'm a fortress.\""
    cg "The beanbag is not designed for anything graceful. They laugh the whole time: when his elbow knocks a foam helmet off the rail, when her sock gets caught, when the beanbag makes a long rude noise and she says \"that was the BEANBAG\" very seriously to nobody."
    cg "Then they stop laughing. The mirror with its lightbulbs, and the two of them in it. Her hand flat on the glass, her breath fogging it, her voice in his ear, saying his name like a question she already knows the answer to."
    cg "She's not loud. That's the surprise. The girl who screams at jump scares for four hundred thousand people goes completely quiet, eyes open, holding on to him like the floor is moving."
    sd "Footsteps. Heavy ones, outside the booth. A torch beam slides over the cardboard robots and stops on the curtain."
    call guard_pass
    cg "After. Tangled on a beanbag built for one, glitter on everything, Señor Bubbles face down on the floor where he fell. She takes a photo of their two hands, fingers laced, nothing else. \"For me. Not for chat.\""

    ki "Happy almost New Year."
    p "Happy almost New Year, Kiki."
    ki "Can I be honest? I thought you'd be on your phone by now. Guys usually check their phone right after. Like they're checking the score."
    menu:
        "Leave the phone face down and pull her closer.":
            sd "She makes a small happy noise into his neck and doesn't say anything for a whole minute, which for Kiki is a world record."
            $ point("kiki")
        "\"What's the score?\"":
            ki "Oh, you're dead. You're so dead."
            sd "She hits him with Señor Bubbles until they're both laughing again."
    ki "You still have glitter on your face. I'm not going to tell you where else."
    $ mark("glitter")
    ki "Go. Go before Duarte comes back for his robots. I'm going to lie here and be a normal person about this."
    sd "As he slips out through the curtain, she's already got the phone up, recording a voice note to nobody, whispering: \"okay. okay okay okay.\""
    $ set_stage("kiki", 3)
    return


## Between meeting her and the café (stage 1). At the gate late in the evening, the café is over.
label kiki_chat_1:
    if here == "gate_b12" and clock >= 22 * 60:
        sd "Kiki, at the gate, ring light folded in her lap, Señor Bubbles wearing her sunglasses."
        ki "I waited at the café. Like, a normal amount. Then a slightly sad amount."
        ki "It's fine! Chat said you were probably saving a puppy. Were you saving a puppy?"
        p "Not exactly."
        ki "Yeah. I figured."
    elif "kiki_c1a" not in flags:
        $ flags.add("kiki_c1a")
        sd "Kiki is ranking every food in the airport on a napkin. Burger place: 6. Sushi conveyor: 2. Churros: 11 out of 10."
        ki "The café, later. Mysterious stranger cameo. I'll text you. I'm practising your intro."
        ki "'He came from nowhere. He sells something. Possibly to dentists.'"
        ki "Okay, help me. Churros or the sad sushi for the stream snack? Be honest. My brand depends on it."
        menu:
            "\"Churros. Obviously.\"":
                ki "Correct. You get one."
                sd "She tears one in half, looks at it, and gives him the bigger half. It feels like a bigger deal than a churro."
            "\"The sushi. Out of pity.\"":
                ki "Oh, you're soft. You're a soft man. I'm going to tell chat you rescue sushi."
    elif "kiki_c1b" not in flags:
        $ flags.add("kiki_c1b")
        sd "Kiki is at the window, watching the snowplough go round in slow circles, Señor Bubbles pressed against the glass so he can see too."
        ki "Do you think the guys who drive those are happy? They look happy. They look like they're doing the most important job in the world and they know it."
        p "Maybe they are."
        ki "I want that. Not the snowplough. The knowing."
        sd "She says it lightly, and then she bumps her shoulder against his so it doesn't have to be a big deal."
    else:
        ki "You keep coming back. Chat's going to think it's fate."
        ki "I'm going to think it's fate. Keep your phone on. Don't make me look sad on camera."
    return

## Between the café and the booth (stage 2): she's back on stream, wherever she is.
label kiki_chat_2:
    if "kiki_rdv_over" in flags:
        if "kiki_over_said" not in flags:
            $ flags.add("kiki_over_said")
            sd "Kiki sees him and does a big, bright, professional smile. It's the one she does for the camera."
            ki "Hi! It's fine. Seriously. I'm a professional, I can do a happy face for hours."
            ki "Señor Bubbles isn't talking to you, though. That's his decision. I respect it."
        else:
            sd "Kiki waves, small, and goes back to her phone."
        return
    if "kiki_stood_up" in flags and "kiki_stood_up_said" not in flags:
        $ flags.add("kiki_stood_up_said")
        sd "Kiki sees him and does a very big, very fake smile."
        ki "Heyyy. So. I sat behind a curtain in the dark for an hour. With Señor Bubbles. Talking to him. About you."
        ki "He thinks you're a flake. I said give him a chance. Was I right?"
        menu:
            "\"I'm really sorry. I messed up.\"":
                ki "...Okay. That's a real sorry. I can tell the difference, I get fake ones in chat all day."
                ki "The new time's on your phone. Don't make Señor Bubbles right."
                $ point("kiki")
            "\"I got held up. Airport stuff.\"":
                ki "'Airport stuff.' At an airport. Wow. Very specific."
                sd "She's smiling, but she's holding the axolotl a little tighter than before."
            "\"Was he jealous?\" (smooth)":
                ki "Don't. Don't be charming at me right now."
                ki "...He was a bit jealous. Check your phone."
        return
    if here == "gate_b12":
        ki "You're still sparkly. I can see you from across the terminal. You're like a lighthouse."
    elif "kiki_c2a" not in flags:
        $ flags.add("kiki_c2a")
        sd "Kiki, live again, phone on the tripod, reading comments out loud. She sees him and does a little wave below the table, where chat can't see."
        ki "Chat says hi. Chat also says, quote, 'check your phone, dentist man.' I didn't tell them that. I definitely didn't."
        chat "we know everything / the booth 👀 / dentist man is BACK"
        ki "I'm muting you all. Not really. Kind of."
        sd "When the stream goes to an ad break, she leans over the table and says it quietly, just for him."
        ki "I keep touching my mouth. Is that weird? It's weird. Don't answer that."
    elif "kiki_c2b" not in flags:
        $ flags.add("kiki_c2b")
        sd "Kiki has stepped away from the camera to stretch. She does it like a cat, arms over her head, jumper riding up."
        ki "My back is ninety years old. Streaming is a young woman's game and I'm twenty-five, I'm ancient."
        ki "Hey. Can I ask something? Do you actually like me, or do you like the bit? People usually like the bit."
        menu:
            "\"I like you. The bit's a bonus.\"":
                ki "...Okay. Good answer. I'm going to go back on camera now and be very red in the face about it."
            "\"Is there a difference?\"":
                ki "Yes. A big one. You'll find out."
                sd "She smiles, but she goes back to the camera a little quicker than she needs to."
    else:
        ki "Check your phone. Or whatever. I'm not counting. I'm counting."
    return

## After the booth (stage 3), or after everything else.
label kiki_chat_3:
    if "kiki_c3a" not in flags:
        $ flags.add("kiki_c3a")
        sd "Kiki, hair back up in buns that are not quite as neat as before, Señor Bubbles in her lap."
        ki "Don't look at me like that, I'll start giggling, and then everyone will know, and then I'll have to make a video about it."
        ki "I'm joking. I won't make a video. It's mine."
    else:
        sd "Kiki is half asleep against her backpack. She opens one eye when he sits near her."
        ki "Hi. I'm resting my eyes. My eyes have been through a lot."
        sd "Without opening the other eye, she holds out her pinky. He hooks it with his. She goes back to sleep like that."
    return

label kiki_chat_0:
    sd "Kiki, at the gate, filming herself eating a sad sandwich for her followers. She waves at him the way you wave at someone from school."
    ki "Hiii. Stuck in the same airport, huh? Small world. Big delay."
    ki "I lost forty euros to a claw machine earlier. Don't ask. Actually, ask. It's a good story. It's a sad story. It's both."
    return

label kiki_closed:
    sd "Kiki sees him and becomes extremely interested in her phone."
    ki "No thank you."
    $ spend(5)
    return

label kiki_not_tonight:
    ki "Hey. I had fun. I just don't think I want to, um, do the curtain thing. With you. No offence."
    ki "Some offence. A little."
    ki "You're nice. You're just kind of... somewhere else. The whole time. I can tell. I talk to people through a screen all day, I know what it looks like when someone isn't really there."
    return

label stay_kiki:
    scene bg_popcon with fade
    play sound "audio/sfx/ping.ogg"
    pa "This is the final call for AW 318 to Lisbon. Gate B12 is now closing."
    ki "Was that our plane?"
    p "That was our plane."
    ki "My panel. My costume. My four months."
    ki "...Okay this is actually kind of the best content I've ever had."
    $ clock = 24 * 60
    sd "At five to midnight she goes live from behind the curtain, just her face in the pink neon and his hand in the corner of the frame. Thirty thousand people count down with them from ten."
    chat "10 / 9 / 8 / WHO IS THE HAND / 3 / 2 / 1 / HAPPY NEW YEAR KIKI 🎆🎆🎆"
    ki "Happy New Year, chat. Happy New Year, hand."
    play sound "audio/sfx/ringtone.ogg"
    th "My phone. Klara, at midnight, from a rooftop in Lisbon."
    menu:
        "Answer, and tell her the truth.":
            stop sound
            kl "Happy New Year! Wait. Marta is screaming. Marta says you're on kikiboom's stream. In a CHANGING ROOM. Is that your HAND?"
            p "Klara. I'm not on the plane. I have to tell you something. A lot of somethings."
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
