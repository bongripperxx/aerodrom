## Kiki Moreira, 25. Streamer (kikiboom), pastel, loud, warm, sharper than she lets on, and a grown woman who
## will mention her mortgage. She moves around the terminal (food court, Duty Free, café, bar, the gate; SCHEDULES
## in state.rpy). You can meet her anywhere; the kiss happens live on stream at the café (from 19:00) once she's
## close enough to you (KISS_NEED); then she texts you a time at the closed Pop Con booth, behind the cosplay
## curtain (SEX_NEED). Being on her stream is how Klara's little sister finds you.
##
## How to talk to her: be a dork with her, play along, and say things properly. She warms up fast and she's easy
## to make laugh. Smooth lines make her roll her eyes (no harm done, no point either). Treating her like a kid,
## or like content, cools her (cool()); calling her too old for plushies or telling her to tone it down is a
## mistake. Most answers change nothing: they're there so you're always in the conversation.
## (good=True) marks the answer she likes best; the automated tests use it.
## The chats between her scenes change each time you come back (kiki_c1a, kiki_c1b, ...).

label kiki_1:
    if here != "food_court":
        jump kiki_1_elsewhere
    sd "The claw machine in the corner of the food court, pink and glowing. She's pressed against the glass with both hands, watching the claw drop, close on a pink axolotl plush, lift it, and let it go."
    ki_q "NO. No no no no. You had it. You HAD it."
    menu:
        "\"Noooo. Not like this.\"" (good=True):
            $ point("kiki", 3)
            sd "He says it with real grief, both hands on his head. She whips round and points at him."
            ki_q "THANK you. Somebody gets it. That was a tragedy. That was a Greek tragedy, in a box."
        "\"Close one.\"":
            $ point("kiki", 1)
            ki_q "Close doesn't count. Close is how they get you."
        "\"You're going to break the glass.\"":
            $ point("kiki", 2)
            ki_q "Good. Then I'll just take him. Like a heist."
    sd "She feeds it another two euros. Her phone is on a little tripod on the machine, filming nothing in particular."
    ki_q "Don't look at me like that. I know it's rigged. I'm twenty-five, I have a mortgage and an accountant, and I am allowed to waste thirty-eight euros on a claw machine on New Year's Eve."
    menu:
        "\"Thirty-eight?\"":
            $ point("kiki", 1)
            ki_q "Forty now. Shh. I'm concentrating."
        "\"A mortgage AND an accountant? You're terrifying.\"" (good=True):
            $ point("kiki", 3)
            ki_q "I KNOW. I'm a real adult. I have a pension. I don't know what it does, but I have one."
            ki_q "Forty euros now. Shh. I'm concentrating."
        "\"I'm not judging. I'm just watching.\"":
            $ point("kiki", 2)
            ki_q "Everybody says that. Then they judge. Watch harder, then. Shh."
    sd "The claw drops. It brushes the axolotl's head affectionately and comes back up empty."
    ki_q "I hate him. His name is Señor Bubbles and I hate him."
    menu:
        "\"Let me try.\" (10 min)" (good=True):
            $ point("kiki", 3)
            sd "He takes the joystick. First go: nothing. Second go: nothing, and she makes a noise like a kettle. Third go, he lines it up along the tail instead of the head."
            sd "The claw closes. Señor Bubbles rises, swings, and drops down the chute."
            ki_q "SHUT UP. Shut UP. You did it. You absolute— chat, chat, a stranger just won me Señor Bubbles, I'm going to marry him."
            $ flags.add("kiki_bubbles")
            $ spend(10)
            menu:
                "\"Me or the axolotl?\"" (good=True):
                    $ point("kiki", 3)
                    ki_q "Undecided. He's got better hair."
                "Hand him over with a little bow.":
                    $ point("kiki", 2)
                    sd "He presents Señor Bubbles with both hands, like a sword to a queen. She takes him with both hands, very seriously."
                    ki_q "I accept this offering. You may rise."
                "\"You owe me two euros.\"":
                    $ point("kiki", 1)
                    ki_q "I owe you my LIFE. And two euros. Mostly the life."
        "\"You know these are rigged to pay out once every few hundred goes?\"":
            $ point("kiki", 1)
            ki_q "Yes! I know! That's the whole point! It's gambling for people who like plushies!"
            ki_q "...Okay that came out sad."
            sd "She tries once more. The claw drops, wobbles, and by some miracle hooks the axolotl by its gills. It drops down the chute."
            ki_q "Oh. Oh! Science was wrong! You were wrong!"
            $ flags.add("kiki_bubbles")
            menu:
                "\"I'm happy to be wrong.\"" (good=True):
                    $ point("kiki", 3)
                    ki_q "You're happy to be wrong. Write that down. That's rare in a man."
                "\"Statistically, I'm still right.\"":
                    $ point("kiki", 1)
                    ki_q "Statistically you're no fun. Look at him. Look at his little face. Tell him he's a statistic."
        "\"Aren't you a bit old for stuffed animals?\"":
            $ point("kiki", 0)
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
    menu:
        "Put your hands up." (good=True):
            $ point("kiki", 3)
            sd "He raises both hands, slowly. She narrows her eyes at him over the axolotl."
            ki_q "Smart. He's armed. He's got gills."
        "\"Can I help you?\"":
            $ point("kiki", 1)
            ki_q "No. But he can help you. He's a very good listener."
        "\"Cute.\"":
            $ point("kiki", 2)
            ki_q "He IS cute. Thank you. Finally."
    ki_q "This is Señor Bubbles. I won him from the claw machine in the food court. It took forty euros. He was worth every cent and I will fight anyone who says otherwise."
    menu:
        "\"He looks like he's worth more.\"" (good=True):
            $ point("kiki", 3)
            ki_q "RIGHT? Thank you. Finally, a man of taste."
        "\"Forty euros? You know those machines are rigged?\"":
            $ point("kiki", 1)
            ki_q "Yes! I know! That's the whole point! It's gambling for people who like plushies!"
            ki_q "...Okay, that came out sad."
        "\"Does he have a passport?\"":
            $ point("kiki", 2)
            ki_q "He's travelling as hand luggage. Don't tell anyone. He's technically a liquid."
        "\"Aren't you a bit old for stuffed animals?\"":
            $ point("kiki", 0)
            ki_q "Aren't you a bit old to be rude to strangers in airports?"
            sd "She turns Señor Bubbles to face away from him, to protect him."
            $ mistake("kiki")

label kiki_1_after:
    sd "She hugs the axolotl to her chest and looks at him over its head, properly, for the first time. Lilac hair in two buns, glitter on her cheekbones, a pink puffer jacket that could survive the Arctic."
    ki "I'm Kiki. Kiki Moreira. Kikiboom, if you're terminally online."
    call show_profile("kiki")
    menu:
        "\"[player_name]. Not online at all, apparently.\"":
            $ point("kiki", 2)
            ki "That's okay. That's honestly kind of hot. A man with no notifications."
        "\"Kikiboom? Like an explosion?\"" (good=True):
            $ point("kiki", 3)
            ki "Like an explosion! Nobody ever gets that! I was going to be Kikibang but my mum said it sounded rude."
            p "[player_name]. Not online at all, apparently."
            ki "That's okay. You can be Kikiboom-adjacent. It's an honour. There's no merch."
        "\"I know. You're even cuter in real life.\" (smooth)":
            $ point("kiki", 1)
            ki "You do not know. You've got 'who is this' face. It's a very honest face. It's bad at lying."
            p "[player_name]. And no. I didn't."
            ki "See? Honesty. That's the hot part. Not the line. The line was a six."
    if here == "food_court":
        ki "Sit. Sit with me. I bought noodles and then I got distracted by Señor Bubbles and now they're cold, and cold noodles are better shared. That's a fact."
        sd "A plastic table between a burger place and a sushi counter with three sad salmon rolls going round and round. She pushes the noodles into the middle and hands him the second fork like it's a formality."
    else:
        ki "Sit. Sit with me. I bought way too many snacks for the stream and I can't be seen eating all of them, it's bad for the brand."
        sd "She clears a space and pushes a bag of gummy sharks into the middle, and holds it open for him like it's a formality."
    menu:
        "Sit, and take what she offers." (good=True):
            $ point("kiki", 3)
            sd "He sits. He eats. She watches him do it like it's a test, and nods, like he passed."
        "\"I'm not really hungry.\"":
            $ point("kiki", 1)
            ki "Nobody's hungry at airports. We eat out of fear. Take one."
            sd "He takes one. She looks pleased out of all proportion."
        "\"Are you trying to fatten me up?\"":
            $ point("kiki", 2)
            ki "Yes. For winter. It's a long winter. Six hours."
    ki "So. What do you do? And don't say 'this and that.' Men who say 'this and that' are either spies or unemployed."
    menu:
        "\"I sell booking software. To dentists.\"" (good=True):
            $ point("kiki", 3)
            ki "To... dentists."
            p "Appointments, reminders, the little text that says 'see you Tuesday.' That's me."
            ki "Okay, that's the least sexy job I have ever heard in my life."
            ki "I love it. Say it again but slower."
            $ flags.add("kiki_dentist")
            menu:
                "Say it again. Slower." (good=True):
                    $ point("kiki", 3)
                    p "I sell... booking software..."
                    ki "Stop, stop, I'm going to choke on a noodle."
                "Say it again, in a deep movie-trailer voice.":
                    $ point("kiki", 2)
                    p "In a world... where nobody remembers their appointment..."
                    ki "STOP. Oh my god. You're a dork. You're a secret dork. I knew it."
                "\"No. You'll laugh.\"":
                    $ point("kiki", 1)
                    ki "I'm going to laugh anyway. Might as well give me the good version."
        "\"I'm in tech.\" (smooth)":
            $ point("kiki", 1)
            ki "Mmm. 'In tech.' That's what the guys who wear vests over their shirts say."
            menu:
                "\"I'm not wearing a vest.\"":
                    $ point("kiki", 2)
                    ki "Spiritually you are."
                "\"How do you know about the vests?\"":
                    $ point("kiki", 1)
                    ki "I've been to tech conferences. I've seen things. Spiritually, you're wearing one."
                "Look down at your shirt, just in case" (good=True):
                    $ point("kiki", 3)
                    ki "{dir}(delighted){/dir} You CHECKED. Spiritually you are."
            sd "She narrows her eyes at him until he cracks."
            menu:
                "Crack. \"Booking software. For dentists.\"":
                    $ point("kiki", 2)
                "Hold out for three more seconds":
                    $ point("kiki", 1)
                    sd "He makes it to two."
                    p "Booking software. For dentists."
            ki "THERE it is. See? Honesty. It suits you."
            $ flags.add("kiki_dentist")
        "\"Whatever you want me to do.\" (bold)":
            $ point("kiki", 1)
            ki "Oh, wow. Okay. Straight in, no seatbelt."
            ki "I want you to finish these noodles. That's what I want you to do. For now."
            sd "She says 'for now' into her drink, and doesn't look at him while she says it, which is somehow louder."
            menu:
                "\"For now?\"" (good=True):
                    $ point("kiki", 3)
                    ki "{dir}(into the drink){/dir} I didn't say that. The noodles said that."
                "Finish the noodles, as instructed":
                    $ point("kiki", 2)
                    ki "Look at you. Following instructions. That's rare in the wild."
                "Offer her the last bite":
                    $ point("kiki", 1)
                    ki "Ew, no, they're cold. ...Okay, one bite."

    ki "My turn. I talk to the internet for a living. Four hundred and ten thousand people, which sounds huge until you realise most of them are watching at three in the morning in their underwear."
    ki "I play games, I build costumes, I scream when things jump out at me. People pay me to scream. It's a real job. I have an accountant. I keep saying I have an accountant because my mum still doesn't believe it."
    menu:
        "\"I believe in the accountant.\"" (good=True):
            $ point("kiki", 3)
            ki "Thank you. Can you call my mum? Just tell her. 'Mrs Moreira, the accountant is real.'"
        "\"How do you get paid to scream?\"":
            $ point("kiki", 2)
            ki "Donations. Someone once paid fifty euros to make me say 'moist' in a Scottish accent. I did it. I'm not proud. I'm a little proud."
        "\"So you're an influencer.\"":
            $ point("kiki", 0)
            ki "Streamer. Influencers sell you tea that makes you poo. I scream at video games. There's a hierarchy."
            sd "She says it with a smile. It's a smile she's clearly done a few hundred times."
    ki "I'm hosting the New Year's panel at Pop Con in Lisbon. At ten. In a costume that took me four months. Which is currently in a suitcase in the hold of a plane in Frankfurt, so, that's going great."
    menu:
        "\"Four months? Show me.\"" (good=True):
            $ point("kiki", 3)
            sd "She has the phone out before he finishes the sentence. Photo after photo: foam armour being cut on a kitchen floor, a helmet with tiny lights in it, her in safety goggles with a hot-glue gun, grinning."
            ki "Captain Starfruit. She's mine, I made her up. She's a space pirate who only steals things that are lonely."
            menu:
                "\"That's actually lovely.\"" (good=True):
                    $ point("kiki", 3)
                    ki "Right? Nobody ever says that. Everybody just says 'is that comfortable.' It's not. It's not comfortable. It's art."
                "\"What kind of lonely things?\"":
                    $ point("kiki", 2)
                    ki "Odd socks. The last biscuit. That one guy at the party who's just looking at the bookshelf. She takes him home and he's fine."
                "\"Is it comfortable?\"":
                    $ point("kiki", 1)
                    ki "Ugh. Everybody asks that. No. It's not comfortable. It's art."
        "\"They'll find the suitcase. Probably.\"":
            $ point("kiki", 1)
            ki "'Probably.' Wow. You'd be terrible at hospitals."
            ki "No, you're right. Probably. And if not, I'll host the panel in this jacket and tell everyone it's a bold choice."
        "\"You could just go as yourself.\" (smooth)":
            $ point("kiki", 1)
            ki "Ugh. That's such a line."
            ki "...It's a good line. I'm annoyed that it worked a little bit."
    ki "Wait, you're on the Lisbon one too, right? AW 318? I saw you at B12 looking tragic at the board. We're delay buddies. That's a real thing. I just made it real."
    menu:
        "\"Delay buddies. I'll get us matching lanyards.\"" (good=True):
            $ point("kiki", 3)
            ki "Pink ones. With our names on. And a little plane. Oh no, I actually want them now."
        "\"I wasn't looking tragic. This is my face.\"":
            $ point("kiki", 2)
            ki "Oh, no, honey. That's worse."
            sd "She pats his hand, kindly, like a nurse."
        "\"I was hoping you'd notice me.\" (smooth)":
            $ point("kiki", 1)
            ki "I noticed your sad face. Not you. Don't get ideas."
            ki "...Get a few ideas."

    ki "You've got boyfriend energy, you know. Like, a guy who has a girlfriend and is being very normal about it."
    menu:
        "\"I do. She's in Lisbon.\"" (good=True):
            $ point("kiki", 3)
            $ flags.add("kiki_knows")
            ki "Oh. Okay. Thanks for saying it. Most guys wait till they've already, like, bought me a drink."
            ki "That's, um. Noted. I'm noting it."
            sd "She fiddles with Señor Bubbles' gills for a long time."
            ki "Is she nice?"
            menu:
                "\"She's very nice.\"":
                    $ point("kiki", 1)
                    ki "Yeah. That's the worst answer. Okay. I'm still glad you sat down."
                "\"Nicer than me.\"" (good=True):
                    $ point("kiki", 3)
                    ki "Oof. Okay. That's honest. That's honest in a way that's going to keep me up tonight."
                    ki "I'm still glad you sat down."
                "\"I don't want to talk about her.\"":
                    $ point("kiki", 1)
                    ki "Okay. Then we won't. That's allowed."
        "\"Single. Very, very single.\"":
            $ point("kiki", 1)
            $ flags.add("kiki_lied")
            ki "Huh. My boyfriend-energy radar is usually so good. It's broken. Señor Bubbles broke it."

    sd "Her phone buzzes against the table. Then again. Then it doesn't stop."
    ki "That's chat. They know I'm at an airport, they think I'm doing a bit. I'm always doing a bit. I don't know how to not do a bit."
    menu:
        "\"You don't have to do one with me.\"" (good=True):
            $ point("kiki", 3)
            sd "She opens her mouth for a joke. Nothing comes out. She closes it again."
            ki "...Okay that was nice. That was too nice for a food court. Rein it in."
        "\"What are they saying?\"":
            $ point("kiki", 2)
            ki "'kiki found a man.' 'is he lost.' 'he looks like he irons his jeans.'"
            p "I don't iron my jeans."
            ki "That's exactly what a jeans-ironer would say. Chat's never wrong."
        "\"Am I going to be famous?\"":
            $ point("kiki", 0)
            ki "Oh. Ha. Maybe? Everybody asks that."
            sd "She turns the phone face down. Not angrily. Just the way you'd put away something you've been asked to share a lot."
    ki "I'm going live from the café later. 'Stuck at the airport on New Year's,' very relatable content. You could be my mysterious stranger cameo. I'll text you when."
    ki "You don't have to. Unless you want to. I'm just saying the café is a place that exists."
    menu:
        "\"I'll be there.\"" (good=True):
            $ point("kiki", 3)
            ki "Okay. Cool. Cool cool cool. Very normal reaction from me, everybody."
        "\"Only if I get a stage name.\"":
            $ point("kiki", 2)
            ki "You're Mysterious Stranger. Capital M, capital S. You can't change it, it's on the posters."
        "\"I'll think about it.\" (smooth)":
            $ point("kiki", 1)
            ki "Think fast. It's a short evening."
    sd "She tucks Señor Bubbles under her arm like a rescued cat, waves with the other hand, and walks into a bin on the way out. She apologises to the bin."
    $ set_stage("kiki", 1)
    return


label kiki_2:
    scene bg_cafe with dissolve
    $ play_theme("kiki")
    sd "Café Bean There. Kiki has taken over a corner table with a ring light the size of a dinner plate and Señor Bubbles propped against the sugar."
    $ shot("mid")
    if "kiki_bubbles" not in flags:
        sd "There's an empty space where a plush would go. She has put a napkin there with a face drawn on it."
    ki "Chat, chat, CHAT. This is him. The guy. The Señor Bubbles guy."
    menu:
        "\"Hi, chat.\" Completely deadpan." (good=True):
            $ point("kiki", 3)
            chat "HI GUY / the deadpan 😭 / he's a natural"
            ki "See? I told you. He's got range. He's got no range. It's the same thing."
        "Wave at the camera.":
            $ point("kiki", 2)
            chat "he waved 🥺 / wave back everyone / 👋👋👋"
        "Stand there, frozen.":
            $ point("kiki", 1)
            chat "he's buffering / is the stream lagging / no that's just him"
            ki "He's shy! Give him a second. He's loading."
    chat "WHO IS HE 👀 / kiki has a husband now / he looks like he sells something to dentists"
    if "kiki_dentist" in flags:
        ki "He DOES. Chat, he does. He sells booking software to dentists. I'm not joking. Tell them."
        menu:
            "\"I sell booking software to dentists.\"" (good=True):
                $ point("kiki", 3)
                chat "😭😭😭 / the most normal man alive / i would let him book me"
                ki "Chat. Behave."
            "\"I'm a spy. The dentists are a cover.\"":
                $ point("kiki", 2)
                chat "SPY / he's lying he's a dentist guy / the dentists know too much"
                ki "He's a spy, chat. That's canon now. I don't make the rules. I do make the rules."
            "\"I'd rather not say on camera.\"":
                $ point("kiki", 1)
                chat "mysterious 🕵️ / it's the dentists / it's definitely the dentists"
    else:
        th "How."
    ki "Okay, sit. You're the guest. Guests get the good chair. The good chair is the one that doesn't wobble, I tested all of them."

    ki "We're playing Would You Rather. Airport edition. Ready?"
    ki "Would you rather sleep at the gate in a puddle of someone else's coffee, or in a sleep pod with a stranger who snores?"
    menu:
        "Stay in frame and play along" (good=True):
            $ point("kiki", 3)
            $ flags.add("on_stream")
            p "The pod. Depends on the stranger."
            ki "Ooooh. Chat, he said it depends on the stranger."
            chat "KISS / this is better than the ball drop / 🥐🥐🥐"
        "Lean out of the camera's view and answer from off-screen":
            $ point("kiki", 1)
            p "The pod. Depends on the stranger."
            ki "He's shy, chat. Camera-shy. It's hot actually, don't tell him."
            chat "shy king / show him!! / kiki is blushing"
        "Grab her phone and pull a face into the lens":
            $ point("kiki", 2)
            $ flags.add("on_stream")
            sd "He leans in, cheek to cheek with her, and crosses his eyes at three thousand people."
            ki "OH MY GOD. Chat, he's feral. I love him."
            chat "FERAL / kiki and the dentist guy 💍 / clip it CLIP IT"

    ki "Round two. Would you rather be stuck here till New Year's Day, or get to Lisbon on time but with no luggage, ever again, for the rest of your life?"
    menu:
        "\"Is there a third option?\"":
            $ point("kiki", 2)
            ki "There's never a third option. That's the whole genre."
            p "Stuck here, then."
        "\"Stuck here. Easy.\"" (good=True):
            $ point("kiki", 3)
            ki "No hesitation. Chat, did you see that? No hesitation."
        "\"That's not a fair question.\"":
            $ point("kiki", 1)
            ki "None of them are fair! That's what makes it a game! Pick!"
            p "Stuck here, then."
    ki "Interesting. Chat, he wants to stay. Why do you want to stay?"
    menu:
        "\"The company's good.\"" (good=True):
            $ point("kiki", 3)
            ki "Stop it."
            chat "HE SAID THE COMPANY 😳 / kiki your face / the company is KIKI"
            ki "My face is fine! My face is normal! It's the ring light!"
        "\"I'm scared of losing my luggage. It has my good socks in it.\"":
            $ point("kiki", 2)
            ki "Oh, that's real. That's so real. Chat, respect the socks."
            chat "respect the socks 🫡 / sock king / ok he's funny"
        "\"Content.\"":
            $ point("kiki", 0)
            ki "...Wow. Okay. That's my line, actually. That's literally my line."
            chat "he's using you for content kiki 💀 / RED FLAG / lmaooo"
            ki "Chat's right. That was a red flag. You can stay, but you're on probation."

    ki "Okay, final segment. Chat's been asking for this all night, so. The Boyfriend Test."
    menu:
        "\"The what?\"":
            $ point("kiki", 1)
        "\"Do I get a lawyer?\"" (good=True):
            $ point("kiki", 3)
            ki "No lawyers. Chat is the jury. Chat is very harsh."
        "\"I've heard of it. I'm scared of it.\"":
            $ point("kiki", 2)
            ki "You should be."
    ki "It's a format! It's not about you! It's three questions, chat votes, and if you pass you get a sticker."
    sd "She holds up a sheet of stickers. They're little gold stars. She's not joking."
    menu:
        "\"I was born for this.\"" (good=True):
            $ point("kiki", 3)
            ki "Confidence! Chat, he's confident. We love a confident fail. Kidding. Maybe."
        "\"I'm going to fail this, aren't I.\"":
            $ point("kiki", 2)
            ki "Probably! That's the fun part!"
        "\"Isn't this a bit cringe?\"":
            $ point("kiki", 0)
            ki "It's a FORMAT. Formats can't be cringe."
            ki "...Okay, they can. It's very cringe. Sit down and do it anyway."
    ki "Question one. It's three in the morning and I'm hungry. What do you do?"
    menu:
        "\"Make you toast. Cut diagonally.\"" (good=True):
            $ point("kiki", 3)
            ki "DIAGONALLY. Chat. CHAT."
            chat "diagonal toast is a love language / PASS / marry him"
        "\"Order whatever you want and pretend I wasn't asleep.\"":
            $ point("kiki", 2)
            ki "Generous. Slightly sad. Chat?"
            chat "pass i guess / he's tired kiki let him sleep / ok"
        "\"Tell you to go back to sleep.\"":
            $ point("kiki", 1)
            ki "Wrong! Wrong answer! The buzzer! Bzzzzt!"
            chat "FAIL / he's never been hungry at 3am in his life / boo 🍅"
    ki "Question two. I've been on stream for nine hours and I'm being weird and loud and I can't stop. What do you say?"
    menu:
        "Nothing. Bring her water and sit with her." (good=True):
            $ point("kiki", 3)
            sd "Kiki doesn't say anything for a second. Then she looks at the camera."
            ki "Okay that one's actually correct. That's annoyingly correct."
            chat "oh he GETS it / that's the one / kiki is quiet. kiki is never quiet."
        "\"Take a break, babe.\"":
            $ point("kiki", 2)
            ki "Close. Good instinct. 'Babe' was a choice."
            chat "the babe 😳 / pass / he called her babe on stream LMAO"
        "\"Maybe tone it down a bit?\"":
            $ point("kiki", 0)
            ki "Oof. Yeah. No. People say that to me a lot."
            sd "She laughs. It sounds fine. It's not quite fine."
            $ mistake("kiki")
    ki "Last one. Final question. For the sticker."
    menu:
        "\"Hit me.\"" (good=True):
            $ point("kiki", 3)
            ki "Okay, big man. Brace."
        "\"I want that sticker.\"":
            $ point("kiki", 2)
            ki "Everyone wants the sticker. Few are chosen."
    ki "Do you think I'm pretty?"
    sd "She says it like a joke, to the camera, with a finger gun. Her ears go pink anyway."
    menu:
        "\"I think you're gorgeous. And you know it.\"":
            $ point("kiki", 2)
            ki "I don't, actually! But thank you! Chat, sticker. He gets the sticker."
            sd "She peels off a gold star and sticks it to the middle of his forehead, very carefully, with her tongue between her teeth."
            chat "STICKER / he got the sticker / I've never gotten the sticker"
        "\"You're very pretty when you're not doing a bit.\"" (good=True):
            $ point("kiki", 3)
            ki "...Rude. Correct, but rude."
            ki "Fine. He gets the sticker. Chat, don't tell anyone I got shy."
            sd "She sticks the gold star on him, crooked, without quite looking at him."
            chat "KIKI GOT SHY / screenshot / we will tell everyone"
        "\"I'm not answering that on camera.\"":
            $ point("kiki", 1)
            ki "Smart. Cowardly, but smart. Half a sticker."
            sd "She tears a gold star in half and sticks the half to his collar."

    if "on_stream" in flags:
        chat "marta.lx: wait. who is that guy / marta.lx: no nvm"
        th "Somebody called marta.lx. Probably nobody."

    ki "Okay chat, I'm going to go be a normal person for twenty minutes. Drink water. Love you. Bye bye bye."
    sd "The ring light goes off. Without it the corner is suddenly small and warm, and she's suddenly a little bit shy."
    ki "Sorry. I get loud on camera. It's like a costume."
    menu:
        "\"I liked the costume.\"":
            $ point("kiki", 2)
            ki "Yeah? What about when it's off?"
            menu:
                "\"I think I like that more.\"":
                    ki "You've known it for nine seconds."
                    p "Good nine seconds."
                "\"Ask me again in an hour.\"":
                    $ point("kiki", 1)
                    ki "Okay. I'm setting a timer. I'm actually setting a timer."
        "\"Don't apologise for being loud.\"" (good=True):
            $ point("kiki", 3)
            ki "...People usually want me quieter. Off camera. Like it's a setting."
            ki "Okay. Stop being nice, I've got glitter in my eye now. Emotional glitter."
        "\"Honestly? It was a lot.\"":
            $ point("kiki", 0)
            ki "Yeah. I know. It's a job."
            sd "She turns the ring light round so it faces the wall, and doesn't look at him for a second."
    sd "She pulls her knees up onto the chair and wraps her arms round them. Without the ring light she looks younger and older at the same time: tired eyes, a chipped nail, a girl who has been talking for an hour to people she can't see."
    ki "Can I tell you something not for chat?"
    menu:
        "\"Always.\"" (good=True):
            $ point("kiki", 3)
            ki "'Always.' You've known me two hours. Okay. I like 'always.'"
        "\"Sure.\"":
            $ point("kiki", 1)
            ki "Okay."
        "\"Is this going in a video?\"":
            $ point("kiki", 0)
            ki "No. Wow. No. That's what 'not for chat' means."
    ki "I really like this part. After the stream. When it's quiet and somebody's still here."
    ki "Usually nobody's still here. Usually it's just me and the ring light and a sandwich."
    menu:
        "\"I'm still here.\"" (good=True):
            $ point("kiki", 3)
            sd "She looks at him over her knees for a long moment. She doesn't make a joke. It's the first time all night."
        "Take her hand.":
            $ point("kiki", 2)
            sd "She lets him. She turns her hand over so it's palm to palm, and looks at it like it's a new thing."
        "\"What kind of sandwich?\"":
            $ point("kiki", 1)
            ki "Egg. Always egg. Airport egg. Don't change the subject. ...Okay, it was a good subject change."
    if "kiki_knows" in flags:
        ki "I know you've got someone. I'm a grown-up. I'm not asking you to explain anything to me. I'm asking if you want to kiss me."
    else:
        ki "So. Mister Very Very Single. Do you want to kiss me, or do I have to make it a segment?"
    menu:
        "\"Yes. Can I?\"" (good=True):
            $ point("kiki", 3)
            ki "You can. You really can."
        "Kiss her":
            $ point("kiki", 1)
            sd "She meets him halfway before he gets there."
        "\"Your followers are going to clip this, aren't they?\"":
            $ point("kiki", 2)
            ki "Ring light's off. Phone's face down. This is just us."
            ki "...But you're right to ask. Okay. Now kiss me."

    cg "The back booth. Her hands on either side of his face, her sunglasses pushed up into her hair. She kisses like she laughs: all at once, and then again."
    menu:
        "Kiss her back, all at once" (good=True):
            $ point("kiki", 3)
            sd "She laughs into it, and doesn't stop."
        "Take her sunglasses off":
            $ point("kiki", 2)
            sd "He folds them and puts them on the table. She grins against his mouth."
            ki "Bold."
        "Slow her down":
            $ point("kiki", 1)
            ki "{dir}(a whisper){/dir} Oh. Slow. Okay. I can do slow. I've never done slow."
    cg "Her cheek against his, the glitter on her face rubbing off onto his jaw, his jacket, his collar. She giggles into his mouth and doesn't stop kissing him."
    menu:
        "Kiss her cheek, glitter and all" (good=True):
            $ point("kiki", 3)
            ki "{dir}(giggling){/dir} You're going to sparkle for a week."
        "\"You're getting glitter on me.\"":
            $ point("kiki", 2)
            ki "I'm getting glitter IN you. It's in your bloodstream now."
    cg "She climbs half onto his lap in the narrow booth, knees either side of his leg, and the giggling stops. Her fingers in his hair. A small surprised sound against his mouth, like she didn't expect to mean it this much."
    sd "The barista coughs. Twice. The second time on purpose."
    barista "We close the tables at nine. Just so you know."
    menu:
        "\"Sorry!\"":
            $ point("kiki", 1)
            barista "Don't be sorry. Be at a different table."
        "Give the barista a thumbs up" (good=True):
            $ point("kiki", 2)
            barista "{dir}(deadpan){/dir} Love that for you."
        "Ignore him":
            $ point("kiki", 1)
            ki "{dir}(into his neck){/dir} Ignore him. He's been in love with me since October."
    sd "She pulls back and looks at him, then bursts out laughing."
    ki "Oh no. You're sparkly. You're SO sparkly. That's not coming off. That's eco glitter, it's biodegradable, it's also forever."
    menu:
        "\"Good.\"" (good=True):
            $ point("kiki", 3)
            ki "Good?? Good. Okay. Good."
        "\"Is there a cure?\"":
            $ point("kiki", 2)
            ki "No. Only acceptance."
        "Try to wipe it off":
            $ point("kiki", 1)
            sd "It moves. It doesn't leave. Glitter never leaves."
    $ mark("glitter")
    ki "And you still have the sticker on. You had a gold star on your face this whole time. I kissed a man with a gold star on his face."
    menu:
        "\"Did you mind?\"":
            $ point("kiki", 2)
            ki "Honestly? Best kiss I've had this year. And this year has like three hours left, so that's not even a joke. It's statistics."
        "\"I earned that star.\"" (good=True):
            $ point("kiki", 3)
            ki "You did. You really did. Best kiss I've had this year. And this year has like three hours left, so that's not even a joke. It's statistics."
        "\"Was I good?\" (smooth)":
            $ point("kiki", 1)
            ki "Fishing! In my café!"
            ki "...Yes. Okay? Best this year. And this year has three hours left, so don't let it go to your head."
    ki "So. You know the Pop Con booth down by pier C? The one with the cardboard robots? It's shut for the night. The guy who runs it is my friend Duarte, and Duarte texted me the code for the padlock so I could leave my ring light there."
    menu:
        "\"Go on.\"" (good=True):
            $ point("kiki", 3)
            ki "Okay. So."
        "\"The robots that look like dads?\"":
            $ point("kiki", 2)
            ki "They DO look like dads. Okay. Focus."
        "\"Duarte sounds very trusting.\"":
            $ point("kiki", 1)
            ki "Duarte trusts everybody. It's his only flaw. Him and the robots."
    ki "There's a changing cubicle at the back. For cosplayers. It has a curtain, and a mirror, and a beanbag the size of a car."
    ki "I'll text you a time. That's information. Just information. Do with it what you want."
    menu:
        "\"I'll take the information.\"" (good=True):
            $ point("kiki", 3)
            ki "Good. Information is very important. Store it somewhere safe."
        "\"Are you inviting me into a changing room?\"":
            $ point("kiki", 2)
            ki "I'm not inviting. I'm informing. Totally different. Legally."
        "Kiss her again, quickly.":
            $ point("kiki", 2)
            ki "Stop it. The barista. The barista's watching. ...Okay, one more."
    $ set_stage("kiki", 2)
    th "On the map, the Pop Con booth is open to me now. Through the back."
    return


label kiki_3:
    scene bg_popcon with dissolve
    sd "The Pop Con booth, after hours. Cardboard robots, a rack of foam swords, a neon sign that says SEE YOU IN LISBON in pink script. The rope across the front sags. The padlock hangs open."
    $ shot("mid")
    sd "At the back, a black curtain with a note pinned to it: {i}Cosplay changing. KNOCK!!{/i} From behind it, a whisper."
    ki "Knock. You have to knock. It says knock."
    menu:
        "\"Knock knock.\"" (good=True):
            $ point("kiki", 3)
            ki "...Who's there?"
            p "Dentist."
            ki "Dentist who?"
            p "Dentist is your eleven o'clock appointment."
            ki "That's not even a joke. That's terrible. Get in here."
        "Knock on the curtain.":
            $ point("kiki", 2)
            sd "He knocks on the curtain. It makes no sound at all. She giggles anyway."
        "Just walk in.":
            $ point("kiki", 1)
            ki "RUDE. What if I was changing? I wasn't changing. But what if."
    sd "She pulls him in by the sleeve."
    if rdv_tries["kiki"] >= 2:
        ki "You came!! The second time! Señor Bubbles owes me five euros. He bet against you. He's very cynical for an axolotl."
    sd "The cubicle: a full-length mirror with lightbulbs round it, a clothes rail of spare costume pieces, a beanbag the size of a small car, and Señor Bubbles sitting on a stool like a chaperone. Kiki is cross-legged on the beanbag in her socks."
    if "kiki_bubbles" not in flags:
        sd "The napkin with the face drawn on it is propped on the stool, like a guest of honour."
    if "loved_gift_kiki" in flags:
        sd "The tiny axolotl is hanging from the mirror by its keyring, facing the wall."
        ki "He's not allowed to watch. He's too young. Señor Bubbles can stay, he's seen things."
    ki "Mind the sword. MIND THE— okay. Okay. Are you alive?"
    menu:
        "\"I've been stabbed. Tell Señor Bubbles I loved him.\"" (good=True):
            $ point("kiki", 3)
            ki "He knows. He's always known. Get up, it's foam."
        "\"That's the third time I've hit something today.\"":
            $ point("kiki", 2)
            ki "Third? Who else made you hit things?"
        "\"Who leaves swords lying around?\"":
            $ point("kiki", 1)
            ki "Cosplayers. We're a menace. We're a public menace with hot-glue guns."
    sd "The neon sign outside buzzes and goes a deeper pink. Through the gap in the curtain they can see a slice of the concourse: a cleaner's trolley, a closed shutter, nobody."
    sd "Behind the curtain it's warm and close and very quiet, the airport reduced to a hum. Her socks have little strawberries on them. Her phone is face down on the beanbag, and for once it's not lighting up."

    ki "I turned off notifications. First time in like, two years. My manager is going to think I died."
    menu:
        "Turn yours off too, and show her." (good=True):
            $ point("kiki", 3)
            sd "He holds his phone up so she can see, and switches it to silent. She watches him do it like it's a magic trick."
            ki "Look at us. Off the grid. Like monks. Horny monks."
        "\"I'm honoured.\"":
            $ point("kiki", 2)
            ki "You should be. Two years. That's longer than my last relationship. Twice."
        "\"Your manager will live.\"":
            $ point("kiki", 1)
            ki "My manager is a man called Rui who sends voice notes that are eleven minutes long. He'll live. He'll live loudly."
    ki "Can I ask you something weird?"
    menu:
        "\"Weirder than the boyfriend test?\"":
            $ point("kiki", 2)
        "\"Always.\"" (good=True):
            $ point("kiki", 3)
    ki "Way less weird. Do you ever feel like you're performing all the time? Even when nobody's watching? Like there's a little ring light in your head?"
    menu:
        "\"All the time. Especially lately.\"" (good=True):
            $ point("kiki", 3)
            ki "Yeah. You have that look. Like a guy who says 'I'm good' a lot."
            menu:
                "\"I say 'I'm good' a lot.\"":
                    $ point("kiki", 2)
                "\"I'm good.\"":
                    $ point("kiki", 3)
                    ki "{dir}(laughing){/dir} See? SEE?"
            ki "Me too. 'I'm good, chat!' Every day. Even the days I'm not."
            sd "She leans her head on his shoulder in the small purple dark."
            ki "You don't have to be good in here. That's the curtain rule. I just made it up."
        "\"No. I'm exactly like this.\"":
            $ point("kiki", 1)
            ki "Liar. Nobody's exactly like this. Not even me."
            ki "...That's okay. You can tell me later. Or never."
        "\"Is that why you do the bits?\"":
            $ point("kiki", 2)
            ki "Ugh. Yes. Obviously. Don't psychoanalyse me in a changing room. That's a second-date thing."
            ki "This is a second date, isn't it. The café was the first. Oh no. We're moving so fast."

    if "kiki_lied" in flags:
        play sound "audio/sfx/buzz.ogg"
        sd "His phone lights up on the beanbag between them. KLARA ❤: where are you?? 💛"
        ki "...Who's Klara with a heart?"
        menu:
            "\"My girlfriend. I lied to you at the claw machine. I'm sorry.\"" (good=True):
                $ point("kiki", 3)
                $ flags.discard("kiki_lied")
                $ flags.add("kiki_knows")
                sd "She's quiet for a long time. Outside, the neon sign buzzes."
                ki "That sucks. That really sucks, actually."
                ki "I'm a grown woman. I still want this. I just want you to know that I hate that you lied, and I'm choosing this anyway, and that's mine, not yours."
                menu:
                    "\"Okay.\"":
                        ki "Okay."
                    "\"Thank you for telling me.\"":
                        ki "Thank you for telling ME. Okay."
                    "Take her hand":
                        ki "...Okay."
            "\"My sister.\"":
                $ point("kiki", 0)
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
        menu:
            "Turn it over":
                pass
            "Switch it off":
                $ point("kiki", 1)
                ki "Off. Wow. Okay. Okay."
        ki "I'm not going to ask about her. I just want to say one thing, and then I'm done."
        ki "I'm not a story you tell later. Like, 'oh, this girl at the airport.' If you're in here, you're in here."
        menu:
            "\"I'm in here.\"" (good=True):
                $ point("kiki", 3)
                ki "Okay. Good."
            "\"You're already the best part of this airport.\" (smooth)":
                $ point("kiki", 1)
                ki "That's a low bar. There's a sushi conveyor with three salmon rolls on it."
                ki "...But okay. I'll take it."
            "\"Can we not talk about stories?\"":
                $ point("kiki", 1)
                ki "Yeah. Okay. Fair. That was the one thing. I'm done."

    ki "I want to. Like, really. Do you? Say it properly. I'm a 'say it properly' girl."
    menu:
        "\"I want to. I've wanted to since Señor Bubbles.\"" (good=True) if "kiki_bubbles" in flags:
            $ point("kiki", 3)
            ki "Oh my god. That's the most romantic thing anyone's ever said to me and it's about an axolotl."
        "\"I want to. I've wanted to since the noodles.\"" (good=True) if "kiki_bubbles" not in flags:
            $ point("kiki", 3)
            ki "The cold noodles? That's so specific. That's so romantic. Okay."
        "\"Yes. I want to.\"":
            $ point("kiki", 2)
            ki "Good. Me too."
        "Kiss her instead of answering.":
            $ point("kiki", 1)
            sd "She lets him, for a second. Then she puts a finger on his mouth."
            ki "Nope. Words. Use your words. I'm a words girl."
            p "I want to."
            ki "Thank you. Good. Me too."
    ki "If I say pineapple, we stop. Pineapple's my word."
    menu:
        "\"Pineapple. Got it.\"" (good=True):
            $ point("kiki", 3)
            ki "You didn't even ask why. Okay. It's because nobody's ever said it by accident in bed. Think about it."
            p "...That's actually very smart."
            ki "I'm very smart! Everybody forgets because of the buns!"
        "\"Why pineapple?\"":
            $ point("kiki", 2)
            ki "Because nobody's ever said it by accident in bed. Think about it."
            p "...That's actually very smart."
            ki "I'm very smart! Everybody forgets because of the buns!"
        "\"We won't need it.\"":
            $ point("kiki", 0)
            ki "Everybody might need it. That's the point of it. Say it back."
            p "Pineapple. Got it."
            ki "Thank you. I'm very smart. Everybody forgets because of the buns."
    call klara_interrupt("kiki")

    cg "The pink neon through the curtain. Her hair coming loose from the buns one pin at a time; she drops each pin on the stool next to Señor Bubbles, who watches, betrayed."
    cg "Her puffer jacket, which takes about a minute to get out of, and which she narrates the whole way: \"there's a zip under the zip, I'm so sorry, this is a fortress, I'm a fortress.\""
    menu:
        "Help with the zip under the zip":
            ki "Thank you. My hero. My hero of zips."
        "Wait, and enjoy the commentary":
            ki "Stop smiling. This is a hostage situation and the hostage is me."
        "\"Is there a third zip?\"":
            ki "Don't. There's a third zip."
    cg "The beanbag is not designed for anything graceful. They laugh the whole time: when his elbow knocks a foam helmet off the rail, when her sock gets caught, when the beanbag makes a long rude noise and she says \"that was the BEANBAG\" very seriously to nobody."
    menu:
        "\"It was definitely the beanbag.\"":
            ki "THANK you. Witness. I have a witness."
        "Kiss her until she stops laughing":
            ki "{dir}(against his mouth){/dir} ...okay. Okay. Not laughing. Very serious."
    cg "Then they stop laughing. The mirror with its lightbulbs, and the two of them in it. Her hand flat on the glass, her breath fogging it, her voice in his ear, saying his name like a question she already knows the answer to."
    menu:
        "\"Look at us.\"":
            ki "{dir}(to the mirror, barely a voice){/dir} Look at us."
        "Say her name back":
            ki "Again."
    cg "She's not loud. That's the surprise. The girl who screams at jump scares for four hundred thousand people goes completely quiet, eyes open, holding on to him like the floor is moving."
    call guard_round("kiki")
    cg "After. Tangled on a beanbag built for one, glitter on everything, Señor Bubbles face down on the floor where he fell. She takes a photo of their two hands, fingers laced, nothing else. \"For me. Not for chat.\""

    ki "Happy almost New Year."
    menu:
        "\"Happy almost New Year, Kiki.\"" (good=True):
            $ point("kiki", 3)
            sd "She smiles at the ceiling like he's said something much longer."
        "\"Does this count as content?\"":
            $ point("kiki", 1)
            ki "Don't you dare. This is the opposite of content. This is... discontent. No. That's wrong. Shush."
        "Pick Señor Bubbles up off the floor and put him back on his stool.":
            $ point("kiki", 2)
            ki "Oh, you're a gentleman. To an axolotl. That's the most important kind."
    ki "Can I be honest? I thought you'd be on your phone by now. Guys usually check their phone right after. Like they're checking the score."
    menu:
        "Leave the phone face down and pull her closer." (good=True):
            $ point("kiki", 3)
            sd "She makes a small happy noise into his neck and doesn't say anything for a whole minute, which for Kiki is a world record."
        "\"What's the score?\"":
            $ point("kiki", 2)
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
        menu:
            "\"No. I'm sorry. I should've come.\"" (good=True):
                $ point("kiki", 3)
                ki "Yeah. You should've. Okay. Thank you for not making up a puppy."
            "\"Big puppy. Very sick.\"":
                $ point("kiki", 1)
                ki "Liar. Cute liar, but liar."
            "\"I didn't think you'd actually wait.\"":
                $ point("kiki", 0)
                ki "I always actually wait. That's my whole problem."
    elif "kiki_c1a" not in flags:
        $ flags.add("kiki_c1a")
        sd "Kiki is ranking every food in the airport on a napkin. Burger place: 6. Sushi conveyor: 2. Churros: 11 out of 10."
        ki "The café, later. Mysterious stranger cameo. I'll text you. I'm practising your intro."
        ki "'He came from nowhere. He sells something. Possibly to dentists.'"
        menu:
            "\"Make it 'He came from Gate B12.'\"":
                $ point("kiki", 2)
                ki "Ooh. Gritty. Grounded. A gate-to-table story."
            "\"Add 'and he's very tall.'\"" (good=True):
                $ point("kiki", 3)
                ki "You're medium. You're a confident medium. Chat will know."
                p "Chat can't see my legs."
                ki "...Okay, fine. 'And he's very tall.' I'm lying for you. On the internet. That's love."
            "\"Do I have to be on the stream?\"":
                $ point("kiki", 1)
                ki "No! Never. You can be a voice. A mysterious voice. Like a radio."
        ki "Okay, help me. Churros or the sad sushi for the stream snack? Be honest. My brand depends on it."
        menu:
            "\"Churros. Obviously.\"":
                $ point("kiki", 2)
                ki "Correct. You get one."
                sd "She tears one in half, looks at it, and gives him the bigger half. It feels like a bigger deal than a churro."
            "\"The sushi. Out of pity.\"":
                $ point("kiki", 1)
                ki "Oh, you're soft. You're a soft man. I'm going to tell chat you rescue sushi."
            "\"Both. Your brand is chaos.\"" (good=True):
                $ point("kiki", 3)
                ki "My brand IS chaos. Nobody's ever said it out loud. You see me."
                sd "She buys both. She gives him the bigger churro and the saddest salmon roll, which she names Gerald."
    elif "kiki_c1b" not in flags:
        $ flags.add("kiki_c1b")
        sd "Kiki is at the window, watching the snowplough go round in slow circles, Señor Bubbles pressed against the glass so he can see too."
        ki "Do you think the guys who drive those are happy? They look happy. They look like they're doing the most important job in the world and they know it."
        menu:
            "\"Maybe they are.\"":
                $ point("kiki", 1)
                ki "Right? Look at him. He's got a little flask."
            "\"Bet he's got a playlist. Snowplough bangers.\"" (good=True):
                $ point("kiki", 3)
                ki "Oh, a hundred per cent. It's all ABBA. He's crying a bit. Happy crying."
            "\"It's probably just a job to him.\"":
                $ point("kiki", 0)
                ki "Wow. Okay. Thanks, Mr Reality."
        ki "I want that. Not the snowplough. The knowing."
        menu:
            "\"You look like you know, on stream.\"":
                $ point("kiki", 2)
                ki "That's the costume. Remember? I'm very good at costumes."
            "\"Nobody knows. The snowplough guy's faking it too.\"" (good=True):
                $ point("kiki", 3)
                ki "...Yeah? You think?"
                p "Look at him. He's gone round that spot four times."
                ki "Oh my god, he has. He's lost. He's just like us."
            "\"You'll figure it out.\"":
                $ point("kiki", 1)
                ki "That's what my mum says. You don't want to sound like my mum. Trust me."
        sd "She says it lightly, and then she bumps her shoulder against his so it doesn't have to be a big deal."
    else:
        ki "You keep coming back. Chat's going to think it's fate."
        menu:
            "\"Maybe it is.\" (smooth)":
                $ point("kiki", 1)
                ki "Don't. I'll believe you. I believe horoscopes. I'm very easy to convince."
            "\"It's a small airport.\"":
                $ point("kiki", 2)
                ki "It is NOT a small airport. It's got two piers and a winter garden. It's fate."
            "\"I keep coming back for Señor Bubbles.\"" (good=True):
                $ point("kiki", 3)
                ki "He knew it. He said, 'that man's coming back for me.' I said, 'be humble, Señor.'"
        ki "Keep your phone on. Don't make me look sad on camera."
    return

## Between the café and the booth (stage 2): she's back on stream, wherever she is.
label kiki_chat_2:
    if "kiki_locked" in flags:
        if "kiki_locked_said" not in flags:
            $ flags.add("kiki_locked_said")
            sd "Kiki spots him and points, both hands, like he's a celebrity and a criminal at the same time."
            ki "You got us PADLOCKED. They put a padlock on a padlock. That's two padlocks."
            ki "I'm not even mad. It's going in a video. Faces blurred. Mostly."
        else:
            sd "Kiki points at him and mouths: padlock. Then she goes back to her stream."
        return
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
            "\"I'm really sorry. I messed up.\"" (good=True):
                $ point("kiki", 3)
                ki "...Okay. That's a real sorry. I can tell the difference, I get fake ones in chat all day."
                ki "The new time's on your phone. Don't make Señor Bubbles right."
            "\"I got held up. Airport stuff.\"":
                $ point("kiki", 0)
                ki "'Airport stuff.' At an airport. Wow. Very specific."
                sd "She's smiling, but she's holding the axolotl a little tighter than before."
            "\"Was he jealous?\" (smooth)":
                $ point("kiki", 1)
                ki "Don't. Don't be charming at me right now."
                ki "...He was a bit jealous. Check your phone."
        return
    if here == "gate_b12":
        ki "You're still sparkly. I can see you from across the terminal. You're like a lighthouse."
        menu:
            "\"You did this to me.\"" (good=True):
                $ point("kiki", 3)
                ki "I did. I'm very proud. It's my best work. Better than Captain Starfruit."
            "\"I tried to wash it off.\"":
                $ point("kiki", 2)
                ki "Ha! Tried. Nobody's ever done it. Eco glitter is forever. It's in your soul now."
    elif "kiki_c2a" not in flags:
        $ flags.add("kiki_c2a")
        sd "Kiki, live again, phone on the tripod, reading comments out loud. She sees him and does a little wave below the table, where chat can't see."
        ki "Chat says hi. Chat also says, quote, 'check your phone, dentist man.' I didn't tell them that. I definitely didn't."
        chat "we know everything / the booth 👀 / dentist man is BACK"
        menu:
            "Wave below the table, where chat can't see." (good=True):
                $ point("kiki", 3)
                sd "She bites her lip so as not to laugh on camera, and fails."
                chat "WHY IS SHE LAUGHING / what's happening under the table / kiki explain"
            "\"Hi, chat.\"":
                $ point("kiki", 2)
                chat "HI DENTIST MAN / he's back!!! / 🦷🦷🦷"
            "Keep out of frame and walk on.":
                $ point("kiki", 1)
                ki "Aaand he's gone. Mysterious. Chat, I'm fine."
        ki "I'm muting you all. Not really. Kind of."
        sd "When the stream goes to an ad break, she leans over the table and says it quietly, just for him."
        ki "I keep touching my mouth. Is that weird? It's weird. Don't answer that."
        menu:
            "\"Me too.\"" (good=True):
                $ point("kiki", 3)
                ki "Okay. Good. Okay. Ad break's over. Go away before I do something on camera."
            "Touch your own mouth, slowly, and say nothing.":
                $ point("kiki", 2)
                ki "Oh, you're evil. That's evil. I'm live in four seconds."
            "\"It's a bit weird.\"":
                $ point("kiki", 1)
                ki "I said don't answer that!"
    elif "kiki_c2b" not in flags:
        $ flags.add("kiki_c2b")
        sd "Kiki has stepped away from the camera to stretch. She does it like a cat, arms over her head, jumper riding up."
        ki "My back is ninety years old. Streaming is a young woman's game and I'm twenty-five, I'm ancient."
        menu:
            "\"You're a fossil. Very well preserved.\"" (good=True):
                $ point("kiki", 3)
                ki "Thank you. I moisturise. I'm a moisturised fossil."
            "Rub her shoulders for a second.":
                $ point("kiki", 2)
                ki "Oh. Oh, that's... no, keep going. Five more seconds. Four. Okay, I'm live, stop."
            "\"Get a better chair.\"":
                $ point("kiki", 1)
                ki "I have a better chair! It's at home! In Porto! I'm in an AIRPORT!"
        ki "Hey. Can I ask something? Do you actually like me, or do you like the bit? People usually like the bit."
        menu:
            "\"I like you. The bit's a bonus.\"" (good=True):
                $ point("kiki", 3)
                ki "...Okay. Good answer. I'm going to go back on camera now and be very red in the face about it."
            "\"Is there a difference?\"":
                $ point("kiki", 0)
                ki "Yes. A big one. You'll find out."
                sd "She smiles, but she goes back to the camera a little quicker than she needs to."
            "\"I like the axolotl.\"":
                $ point("kiki", 2)
                ki "Fair. He's the real star. I'm just his manager."
    else:
        ki "Check your phone. Or whatever. I'm not counting. I'm counting."
    return

## After the booth (stage 3), or after everything else.
label kiki_chat_3:
    if "kiki_c3a" not in flags:
        $ flags.add("kiki_c3a")
        sd "Kiki, hair back up in buns that are not quite as neat as before, Señor Bubbles in her lap."
        ki "Don't look at me like that, I'll start giggling, and then everyone will know, and then I'll have to make a video about it."
        menu:
            "Look at her like that anyway." (good=True):
                $ point("kiki", 3)
                sd "She giggles. Then she hides her whole face in Señor Bubbles."
                ki "I hate you. That's a lie. Go away. Also a lie."
            "Look very seriously at the floor.":
                $ point("kiki", 2)
                ki "Thank you. That's very professional of you. The floor's lovely."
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
    menu:
        "\"That was our plane.\"":
            pass
        "\"Which plane?\"":
            ki "Don't. Don't be cute. I'm having a crisis."
        "Hold her hand":
            sd "She squeezes it hard enough to hurt, and doesn't let go."
    ki "My panel. My costume. My four months."
    menu:
        "\"I'm sorry.\"":
            ki "Don't be. I'm not. ...I'm a little bit. Mostly not."
        "\"There's always next year's Pop Con.\"":
            ki "There IS always next year. Wow. Okay. You're right."
    ki "...Okay this is actually kind of the best content I've ever had."
    $ clock = 24 * 60
    sd "At five to midnight she goes live from behind the curtain, just her face in the pink neon and his hand in the corner of the frame. Thirty thousand people count down with them from ten."
    chat "10 / 9 / 8 / WHO IS THE HAND / 3 / 2 / 1 / HAPPY NEW YEAR KIKI 🎆🎆🎆"
    menu:
        "Wave the hand":
            chat "THE HAND WAVED 😭😭😭"
        "Kiss her, on stream":
            chat "OH MY GOD / KIKI??? / clip it CLIP IT"
            $ flags.add("on_stream")
        "Stay out of shot":
            ki "He's shy, chat. He's a shy hand."
    ki "Happy New Year, chat. Happy New Year, hand."
    play sound "audio/sfx/ringtone.ogg"
    th "My phone. Klara, at midnight, from a rooftop in Lisbon."
    menu:
        "Answer, and tell her the truth.":
            $ point("kiki", 1)
            stop sound
            kl "Happy New Year! Wait. Marta is screaming. Marta says you're on kikiboom's stream. In a CHANGING ROOM. Is that your HAND?"
            p "Klara. I'm not on the plane. I have to tell you something. A lot of somethings."
            sd "He tells her. Kiki turns the stream off without being asked."
            kl "I was going to ask you to move to Lisbon. Happy New Year."
            sd "She hangs up."
            $ unlock_ending("clean_break")
        "Let it ring.":
            $ point("kiki", 1)
            sd "It rings under the pillow. Kiki looks at it, then at him, then turns the stream off."
            ki "You're going to have to deal with that."
            p "Next year."
            ki "It IS next year."
            stop sound
    $ unlock_ending("stay_kiki")
    jump game_end
