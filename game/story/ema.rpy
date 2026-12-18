## Ema Novak, 41. Interior architect, divorced, frank, in no mood to pretend. She is the first woman you
## really meet, ten minutes into the delay, and the bait. Her studio designed the airport's new Skyline Lounge,
## which opens in March; she still has a contractor's key card. She takes you there, through the plastic
## sheeting, and just as it's about to happen, Klara calls.
##   Answer: the moment's gone, Klara is happy, and Ema says come back later (her scene opens at 21:00).
##   Ignore: it happens. Klara doesn't forget: she calls more (story/klara.rpy, klara_x*), she calls in the
##           middle of your later scenes (klara_interrupt), and she asks about six o'clock at arrivals.
##
## How to talk to her: flirt openly. She's forty-one, she's done waiting, and she likes a man who says what he
## wants. Honesty is fine; caution, apologies and moralising cool her (cool()). Her meter only matters later:
## at nine, in the Skyline Lounge, she sleeps with you only if you've been bold enough with her (EMA_NEED).
## (good=True) marks the answer she likes best; the automated tests use it.

label ema_meet:
    sd "Someone sits down in the seat next to him, with two plastic cups of red wine, and holds one out without looking at him."
    em_q "Here. You look like a man who needs airport wine. It's terrible. It's eleven euros. It's New Year's."
    sd "Early forties, auburn waves, a cream trench coat, reading glasses on a thin gold chain. She crosses her legs and the trench coat falls open over a dark green dress that was not chosen for a plane."
    menu:
        "\"Thanks. Are you always this generous with strangers?\"":
            $ point("ema", 1)
            em_q "Only the interesting ones. It's a very short list."
        "\"Only if you drink yours with me.\"" (good=True):
            $ point("ema", 3)
            em_q "Darling, why do you think I bought two?"
        "\"I shouldn't. I'm not really a wine person.\"":
            $ point("ema", 0)
            em_q "Nobody's a wine person at eleven euros. Drink it anyway. It's medicinal."
    em_q "You've been staring at your phone like it's going to bite you. Girlfriend?"
    menu:
        "\"Is it that obvious?\"":
            $ point("ema", 2)
            em_q "Darling, I was married for eleven years. I can see a guilty man from across a terminal."
        "\"No. Just a long day.\"":
            $ point("ema", 1)
            em_q "Mm. Sure. I was married for eleven years, darling. I know what 'just a long day' looks like."
        "\"Are you always this direct?\" (bold)" (good=True):
            $ point("ema", 3)
            em_q "Since about thirty-five. It saves a great deal of time. You'll find out."
    em "Ema."
    call show_profile("ema")
    menu:
        "Tell her your name, and hold her eye" (good=True):
            $ point("ema", 3)
            p "[player_name]."
            sd "She lets it sit for a second, like a wine she's tasting."
        "\"[player_name]. Pleased to meet you.\"":
            $ point("ema", 1)
    em "[player_name]. Good. A short name. I like a man I can call across a room."
    menu:
        "\"Try it. See if I come.\"" (good=True):
            $ point("ema", 3)
            em "{dir}(laughing into her wine){/dir} Oh, I bet you would. Like a very well-dressed spaniel."
        "\"Do you call a lot of men across rooms?\"":
            $ point("ema", 2)
            em "Fewer than I'd like. More than I should."
        "\"Ema's a nice name too.\"":
            $ point("ema", 1)
            em "It's a short one. I like things that get to the point."
    sd "She drinks some of the wine, makes a face at it, and drinks some more."

    em "So, [player_name]. What do you do, when you're not sitting at gates looking guilty?"
    menu:
        "\"I sell booking software. To dentists.\"":
            $ point("ema", 1)
            sd "Ema stops with the cup halfway to her mouth."
            em "You're joking."
            menu:
                "\"Appointments, reminders. The text that says 'see you Tuesday.'\"":
                    $ point("ema", 1)
                "\"I never joke about dentists.\"" (good=True):
                    $ point("ema", 2)
                    em "Nobody does. That's the tragedy of dentists."
            em "My ex-husband was a dentist. For eleven years your little text messages told me when my own husband was busy."
            em "I used to get them by mistake. He'd booked me in. As a patient. 'Ema Novak, cleaning, 9:15.' That was our marriage, in one text."
            $ flags.add("ema_dentist")
            menu:
                "\"I'm so sorry.\"":
                    $ point("ema", 1)
                    em "Don't be. It was the most honest thing that man ever sent me."
                "\"So technically I've been in your marriage longer than you have.\"" (good=True):
                    $ point("ema", 3)
                    em "{dir}(she stares at him, then laughs, loudly, from the stomach){/dir} Oh, that's wicked. You're wicked. Buy me the next one."
                "\"Do you want me to cancel his appointments?\"":
                    $ point("ema", 2)
                    em "Darling. Don't tempt me. I know his password."
        "\"Sales.\" (smooth)":
            $ point("ema", 1)
            em "Of course you do. You've got the hands. Always moving, always reassuring."
            em "What do you sell?"
            p "Software. To dentists."
            em "God help me. My ex-husband was a dentist. Your little text messages ran my marriage."
            $ flags.add("ema_dentist")
        "\"Nothing interesting. Tell me about you.\"" (good=True):
            $ point("ema", 3)
            em "Good move. Men who turn the question round usually either want something or have something to hide."
            em "Which is it with you?"
            menu:
                "\"Can it be both?\"" (good=True):
                    $ point("ema", 3)
                    em "It's always both, darling."
                "\"I want something.\"":
                    $ point("ema", 2)
                    em "Good. Honest. It's always both, darling, but good."

    em "I design interiors. Restaurants, hotels, the occasional rich man's kitchen he never cooks in."
    sd "She points with her cup, down the concourse, to a wall of white hoarding with a printed sign: SKYLINE LOUNGE · OPENING MARCH · WE'RE BUILDING SOMETHING BEAUTIFUL."
    em "And that. Eighteen months of my life. Every lamp, every chair, every stupid little brass hook for your coat. My studio did all of it."
    menu:
        "\"Show me.\"" (good=True):
            $ point("ema", 3)
            em "Patience. You're very keen. I like keen. I'm getting there."
        "\"You must be very proud.\"":
            $ point("ema", 2)
            em "I am. Nobody ever says it. Say it again in March."
        "\"It looks... white.\"":
            $ point("ema", 1)
            em "It's hoarding, darling. Nothing interesting is ever white on the inside."
    em "It's finished, more or less. The furniture's in, still in plastic. The airport's waiting for some inspector to sign a piece of paper."
    menu:
        "\"So you're flying out of your own building.\"":
            $ point("ema", 2)
        "\"Who's the inspector? I'll bribe him.\"" (good=True):
            $ point("ema", 3)
            em "Darling, I've tried. He's incorruptible. It's his only charm."
    em "I'm flying out of my own building to spend New Year's with a man I've decided to leave."
    menu:
        "\"Decided? Does he know?\"" (good=True):
            $ point("ema", 2)
            em "Not yet. I'm saving it. Like a good bottle."
        "\"Good for you.\"":
            $ point("ema", 2)
            em "Thank you. You're the first person I've told. You're a stranger. That's why."
        "\"I'm sorry.\"":
            $ point("ema", 0)
            em "Don't be. I'm not."
    em "He's called Rafael. He has a boat and he calls me 'my girl,' and I'm forty-one, and I've realised I don't want to be anybody's girl."
    em "Same plane as you, darling. AW 318. I watched you read the board. You looked relieved for about one second, and then guilty about it."
    em "I thought I'd do it on the second. Kinder. Now I've got six hours to decide whether I even get on the plane."
    menu:
        "\"Why wait till the second?\"":
            $ point("ema", 2)
            em "Because on the first everybody's hungover and full of promises. You can't leave a man full of promises. It's like kicking a puppy."
            em "On the second, he's just a man with a boat."
        "\"He sounds awful.\"":
            $ point("ema", 1)
            em "He's not awful. That's the problem. Awful is easy. He's nice. He's nice and boring and he thinks women my age should be grateful."
            em "I'm not grateful. I'm hungry."
            sd "She says 'hungry' looking at him over the rim of the plastic cup, and doesn't explain."
        "\"I'd never call you 'my girl.'\" (bold)" (good=True):
            $ point("ema", 3)
            em "No? What would you call me?"
            p "Ema. Across a room."
            em "{dir}(a slow smile){/dir} Oh, you're good. You're dangerous, actually. I can see why she keeps calling."
            $ flags.add("ema_flirted")

    sd "Her phone buzzes. She looks at it, turns it face down on her knee, and doesn't explain that either."
    menu:
        "Don't ask" (good=True):
            $ point("ema", 3)
            em "Thank you for not asking. You'd be amazed how rare that is."
        "\"Rafael?\"":
            $ point("ema", 2)
            em "Rafael. A heart and a little boat. Every hour, like a lighthouse."
    em "Here's my problem, [player_name]. Six hours in a terminal I designed, with people I didn't invite, eating sandwiches in my building."
    em "And I have a key card in my pocket to the only quiet room in this airport. Leather sofas, still in their plastic. A bar with nothing in it. A window onto the runway that cost more than my first flat."
    menu:
        "\"Show me.\"" (good=True):
            $ point("ema", 3)
            em "In a minute. Let me enjoy being asked."
        "\"Is that an invitation?\"":
            $ point("ema", 2)
            em "Patience, darling. I'm describing a room."
        "\"Sounds lonely.\"":
            $ point("ema", 1)
            em "Rooms aren't lonely. People are."
    em "Nobody goes in there. Security walks past now and then, if they remember. If they do: behind the bar, under the plastic. Remember that."
    sd "She finishes her wine, stands, and pulls the trench coat closed. The key card is already between two fingers."
    em "I'm too old to pretend I'm inviting you for the view. I'm also too old to ask twice."
    $ flags.add("ema_met")
    menu:
        th "Six hours. A key card. Klara's champagne in the fridge."
        "Go with her" (good=True):
            $ point("ema", 3)
            call ema_bait
        "\"I can't. I've got a girlfriend.\"":
            $ point("ema", 1)
            $ flags.add("ema_declined")
            em "Good for you. Honestly. I hope she knows what she's got."
            em "I'll be in there anyway. Somebody has to sit on those sofas before the inspector does. If you change your mind, it won't be before nine. I need a nap and a think first."
            sd "She walks off towards the white hoarding, swipes the card, and slips through a gap in the plastic without looking back. She doesn't need to."
            th "I did a good thing. I'd like a medal. I'd also like to stop thinking about the green dress."
    return


label ema_bait:
    call transit(here, "skyline")
    $ here = "skyline"
    $ spend(TRAVEL)
    scene bg_skyline with dissolve
    $ play_place("skyline")
    $ play_theme("ema")
    $ place_caption(_("Skyline Lounge · opening March"))
    sd "Behind the hoarding: a long dark room that smells of new carpet and sawdust. Sofas and armchairs in their plastic covers, like ghosts at a party. A brass bar with no bottles. One wall is glass, floor to ceiling, and through it the runway lights burn green and white in the snow."
    $ shot("mid")
    sd "She doesn't turn the main lights on. She finds a single work lamp on a tripod and points it at the ceiling, so the whole room glows soft and amber."
    em "Welcome to eighteen months of my life. Mind the cables."
    menu:
        "\"This is incredible.\"":
            $ point("ema", 2)
            em "It is, isn't it?"
        "\"So are you.\"" (good=True):
            $ point("ema", 3)
            em "Straight in. Good. I was worried you'd make me talk about lamps first."
            em "...I'm still going to talk about lamps."
        "Trip over a cable.":
            $ point("ema", 1)
            em "I said mind the cables. Most men need telling twice."
    em "Don't touch the walls, the paint's still curing. Touch anything else."
    menu:
        "\"Anything?\"" (good=True):
            $ point("ema", 3)
            em "Patience. Lamps first."
        "Run a hand along the brass bar":
            $ point("ema", 2)
            em "Good choice. Polished by hand. Mostly mine."
        "Keep your hands in your pockets":
            $ point("ema", 0)
            em "Oh, don't be dull."
    sd "She walks along the bar, running one finger over the brass, checking for dust out of habit."
    em "That chair cost four thousand euros. That lamp is from a workshop in Murano. The man who made it is ninety and he cried when I ordered six."
    em "Nobody will notice any of it. They'll come in, eat a croissant, complain about the wifi. That's the job. You make something beautiful and nobody looks up."
    menu:
        "\"I'm looking up.\"" (good=True):
            $ point("ema", 3)
            em "I can see that. You're looking at me, darling, not the lamp."
            p "You're the better design."
            em "Oh, that's a line. That's a terrible line. Say another one."
            $ flags.add("ema_flirted")
            menu:
                "\"I'd say you're the best thing in this room, but you designed the room.\"" (good=True):
                    $ point("ema", 3)
                    em "Mm. Better. Much better. Keep going and I'll stop talking about lamps."
                "\"I only had the one.\"":
                    $ point("ema", 2)
                    em "Honest. I'll take honest. It's rarer than lines."
                "\"Sorry. That was cheesy.\"":
                    $ point("ema", 0)
                    em "Never apologise for a line, darling. Just get a better one."
        "\"Does it bother you? That nobody notices?\"":
            $ point("ema", 1)
            em "It used to. Now I just like knowing. I know where everything is and why. That's a kind of power."
            em "Most people don't know why anything is where it is. Including themselves."
        "Walk over and take off her glasses.":
            $ point("ema", 2)
            sd "He takes the reading glasses off her face, folds them, and lets them drop on their gold chain against her chest."
            em "...Well. Somebody's decided to stop being polite."
            $ flags.add("ema_flirted")

    sd "From the back of the bar she produces two crystal glasses, wrapped in tissue paper, and a bottle of gin with a ribbon round its neck."
    em "A present from the contractor. For when we open. I'm opening it early."
    menu:
        "\"To leaving Rafael.\"" (good=True):
            $ point("ema", 3)
            em "{dir}(a beat, then a real laugh){/dir} To leaving Rafael. God, that felt good to say out loud."
        "\"To March.\" Raise your glass.":
            $ point("ema", 2)
            em "To March. To the inspector. May he never come."
        "\"Should we be drinking that?\"":
            $ point("ema", 0)
            em "No. That's what makes it taste nice."
    sd "She pours two fingers into each glass and sits on the arm of a sofa still in its plastic, facing him, knees almost touching his."
    em "Here's the thing about being forty-one. I don't wait for men to work up the courage. I've done all my waiting. Eleven years of it."
    em "I want you. Right now, in this room. Do you want me?"
    menu:
        "\"Yes.\"":
            $ point("ema", 2)
        "\"God. Yes.\"" (good=True):
            $ point("ema", 3)
            pass
        "\"...I should go.\"":
            $ point("ema", 1)
            $ flags.add("ema_declined")
            em "Then go. No hard feelings. I'll be here after nine, if you find your nerve."
            sd "She raises her glass to him as he slips back out through the plastic."
            $ spend(10)
            jump ema_back_to_gate
    em "Say it again. I like hearing it."
    menu:
        "\"I want you, Ema. Across a room, and a lot closer than that.\"" (good=True):
            $ point("ema", 3)
            em "{dir}(very quietly){/dir} Oh, you are going to be trouble."
        "\"I want you.\"":
            $ point("ema", 2)
        "Say it into her ear, slowly.":
            $ point("ema", 2)
            sd "She closes her eyes while he says it, like she's listening to a piece of music."
    em "Good boy."

    cg "She takes his glass out of his hand and puts it on the bare brass of the bar, then pulls him in by his belt. The runway lights blink behind her through the snow."
    cg "She kisses like a woman who has nothing left to prove: slow, then not slow at all. Red lipstick on his mouth, his jaw, his neck. The green dress has a zip down the back, and she turns around so he can find it."
    menu:
        "Find the zip, slowly":
            em "Good. Slowly. I paid for this dress, and I'd like to watch it go."
        "Kiss the back of her neck first":
            em "{dir}(a breath){/dir} Oh. Somebody taught you manners."
    cg "She tears the plastic off a long leather daybed with one pull. \"Eleven thousand euros. Never been used.\" The dress pools on the new carpet. Her hands are already at his belt buckle, unhurried, smiling at how badly his are shaking on her clasp."

    play sound "audio/sfx/ringtone.ogg"
    sd "His phone. In his back pocket, against her hand. Ringing."
    th "Klara. Of course it's Klara. Klara, with the sunflower dress, at exactly the worst second of my life."
    em "{dir}(not letting go){/dir} Is that her?"
    $ flags.add("bait_done")
    menu:
        th "It rings, and rings."
        "Answer it":
            $ point("ema", 1)
            stop sound
            $ flags.add("bait_answered")
            kl "Hiii! I just wanted to hear your voice before Ines comes over. Why are you whispering?"
            menu:
                "\"Airport. Everyone's asleep. Everywhere's a library.\"":
                    kl "You're sweet."
                "\"Am I?\"":
                    kl "You are. It's cute. Like a spy."
            kl "Okay. Champagne, candles, the projector. And the question. I'm nervous about the question, isn't that silly?"
            menu:
                "\"It's not silly.\"":
                    pass
                "\"What's the question?\"":
                    kl "Nice try. Midnight."
                "Look at Ema while you answer":
                    sd "Ema raises an eyebrow and waits, perfectly patient, in her slip."
                    p "It's not silly."
            kl "Say you love me and go back to your sad sandwich."
            menu:
                "\"I love you.\"":
                    pass
                "\"I love you. Go and light the candles.\"":
                    kl "Bossy. Okay. Love you more."
            sd "When he hangs up, Ema is sitting on the end of the daybed in her slip, lighting a cigarette she knows she can't smoke in here, laughing quietly."
            em "Saved by the girlfriend. I haven't been interrupted by a phone since 2009. I'd almost forgotten how it feels."
            menu:
                "\"I'm sorry.\"":
                    em "No, don't apologise."
                "\"Since 2009?\"":
                    em "Before phones got clever. Before I did."
                "Sit down next to her":
                    sd "She offers him the cigarette. He shakes his head. She tucks it behind his ear instead."
            em "You answered her. Some part of you still wants to be the man who answers."
            em "Go and be a boyfriend for a while. I'll be here till they throw me out. Come back after nine, if you want the rest. And leave the phone outside."
            sd "She zips him back into his jacket herself, like a mother sending a boy to school, and then kisses him once more, slowly, so he won't think it's motherly."
            $ mark("red_lipstick")
            $ suspect(-1)
            $ spend(15)
        "Ignore it":
            $ point("ema", 1)
            $ flags.add("ignored_bait")
            $ flags.add("ema_sex")
            sd "He reaches back, finds the phone by feel, and holds the button down until it stops."
            stop sound
            em "Brave. Or stupid. Let's find out which."
            cg "The daybed, crackling with the last of its plastic. She pushes him down onto it and climbs over him, auburn hair falling around both their faces like a curtain."
            menu:
                "Let her lead":
                    em "Good. You learn fast."
                "Pull her down to you":
                    em "{dir}(laughing into his mouth){/dir} Oh. He has opinions."
            cg "She takes her time, because she can. She tells him exactly what she likes, in a low, amused voice, and laughs when he gets it right on the first try."
            menu:
                "Do exactly as she says":
                    em "Yes. Exactly that. Don't you dare stop."
                "Ask her what else she likes":
                    em "Greedy. Good. Everything else. In order."
            cg "Outside, a plane lands in the snow, its lights sweeping across the brass bar and the ghost-shaped sofas. Inside, his phone buzzes on the carpet, again, and again, and neither of them looks at it."
            menu:
                "Don't look at the phone":
                    em "{dir}(approving, against his throat){/dir} Mm."
                "Glance at the phone":
                    em "Don't you dare."
            call guard_round("ema")
            cg "After. She lies on her stomach across the daybed, reading glasses back on, checking her messages. Red lipstick on his chest, his neck, his collar."
            em "Your girlfriend's called four times. She's either very much in love with you, or she knows."
            menu:
                "\"She's in love with me.\"":
                    em "Then you're a lucky idiot."
                "\"She knows.\"":
                    em "Then you're an unlucky idiot."
                "Take her reading glasses off":
                    em "Don't. I'm reading. {dir}(she lets him){/dir} ...Fine."
            em "Either way, darling, that's tomorrow's problem. Mine is whether I get on that plane at all."
            em "And whether I can get lipstick out of Italian leather. That's an eleven-thousand-euro problem."
            $ mark("red_lipstick")
            play sound "audio/sfx/buzz.ogg"
            $ phone_time = clock_text()
            phone "{b}4 missed calls · Klara ❤{/b}\nKlara ❤: ??? why aren't you answering"
            $ phone_time = None
            $ suspect(2)
            $ spend(30)

label ema_back_to_gate:
    call transit("skyline", "gate_b12")
    scene bg_gate_b12 with dissolve
    $ here = "gate_b12"
    $ spend(TRAVEL)
    $ play_place("gate_b12")
    return


## The Skyline Lounge again, from 21:00, if it didn't happen the first time.
label ema_2:
    sd "The Skyline Lounge. The work lamp is still pointed at the ceiling. Ema has taken the plastic off one sofa, kicked off her shoes, and found a way to put the airport's test screens on: a wall of them, showing fireworks from Sydney, from Tokyo, from places where it's already next year."
    em "You came back. And without the phone in your hand. Look at you, learning."
    if "loved_gift_ema" in flags:
        sd "The peonies are on the bar in an ice bucket, under the work lamp, and the light is exactly right."
    menu:
        "\"I left it outside. Like you said.\"" (good=True):
            $ point("ema", 3)
            em "Obedient. Mm. I could get used to that. Don't let it go to your head."
        "\"You said nine. It's nine.\"":
            $ point("ema", 2)
            em "A man who can tell the time. Rafael never managed it."
        "\"I almost didn't come.\"":
            $ point("ema", 1)
            em "But you did. That's the bit that counts. Don't tell me the rest."
    if "ema_declined" in flags and "bait_done" not in flags:
        em "And you said no at six. I respected that, you know. I respected it for nearly three hours."
        menu:
            "\"So did I.\"":
                $ point("ema", 1)
            "\"I didn't. Not for a minute.\"" (good=True):
                $ point("ema", 3)
                em "Honest. Finally."
        em "Mm. And now?"
    em "I've decided, by the way. I'm getting on the plane. I'm going to leave Rafael in person, on the first, like a grown-up. Hungover promises be damned."
    menu:
        "\"Then let's make the most of tonight.\"" (good=True):
            $ point("ema", 3)
            em "That's the idea, darling. That's always been the idea."
        "\"Good for you.\"":
            $ point("ema", 2)
            em "Yes. It is. Thank you."
        "\"Are you sure?\"":
            $ point("ema", 0)
            em "I'm forty-one, darling. I'm always sure. It's the only perk."
    em "But that's later. Sit."
    sd "He sits. She pours the last of the contractor's gin and curls her feet up under her."
    em "Tell me something. When you're with her, Klara, do you think about other women?"
    menu:
        "\"Yes. All the time. I'm not proud of it.\"" (good=True):
            $ point("ema", 3)
            em "No. You shouldn't be. But you're honest about it, and that's more than most."
            em "My husband thought about other women for eleven years and told me he was thinking about molars."
        "\"No. Only when I'm not with her.\"":
            $ point("ema", 2)
            em "That's a very clever way of saying yes."
        "\"Right now I'm only thinking about you.\" (smooth)":
            $ point("ema", 1)
            em "Of course you are. I'm the only one here, in a very expensive room, with gin."
            em "Still. It's nice to hear."
    em "Now. In words. Same as before."
    menu:
        "\"I want you. I've wanted you since the eleven-euro wine.\"" (good=True):
            $ point("ema", 3)
            em "The wine was terrible. That's very romantic. Come here."
        "\"I want you.\"":
            $ point("ema", 2)
            em "Good boy."
        "Take her glass out of her hand, the way she did yours.":
            $ point("ema", 2)
            em "{dir}(delighted){/dir} Oh, he learns. Good boy."
    call klara_interrupt("ema")
    cg "She stands, and the dress goes over her head in one movement, and she stands there in front of the window, the snow and the runway lights behind her, letting him look."
    menu:
        "\"You're beautiful.\"":
            em "I know. Say it anyway. Slower."
        "Just look":
            em "Good. Take your time. I did all the work on this room too."
    cg "The daybed again, the last of the plastic crackling under them. The fireworks from Hong Kong flickering across her skin from the wall of screens. She's in no hurry at all. Forty-one years of knowing exactly what she wants, and the patience to get it."
    call guard_round("ema")
    cg "After. She's sitting up against the arm of the sofa with her glasses on, doing the crossword in an in-flight magazine, one foot on his chest."
    em "Seven down. 'Unfaithful, nine letters.' Don't answer that."
    $ flags.add("ema_sex")
    $ mark("red_lipstick")
    return


## At nine, if you've been too careful with her all evening.
label ema_not_tonight:
    $ flags.add("ema_no")
    sd "The Skyline Lounge. Ema is at the bar with her coat on and her laptop closed, the gin bottle nearly empty."
    em "I had my nap and my think, darling. You're lovely. You're careful. You've been careful with me all evening."
    menu:
        "\"I was trying to be good.\"":
            em "I know, darling. That's the whole problem."
        "\"Is careful bad?\"":
            em "Careful is lovely. For a dentist."
    em "I've just spent eleven years with a careful man. I'm going to finish this gin, and get on a plane by myself, and like it."
    em "Don't look like that. It's not a punishment. It's taste."
    return


## The Skyline Lounge on the map.
label place_skyline:
    if "ema_no" in flags:
        sd "The Skyline Lounge. Ema, at the bar in her coat, raises her glass to him without getting up. That's all."
        $ spend(5)
        return
    if "guard_report" in flags and "ema_sex" not in flags:
        sd "The Skyline Lounge. A brand-new padlock on the hoarding, and a note in capitals: CLOSED AREA. SECURITY HAS BEEN INFORMED."
        th "Security has been informed. Security informed itself, personally, three times."
        $ spend(5)
        return
    if "ema_sex" in flags:
        sd "The Skyline Lounge. Through a gap in the plastic: the work lamp, the screens, and Ema asleep on the daybed in her trench coat, reading glasses still on."
        th "I leave her to it."
        $ spend(5)
        return
    if clock < 21 * 60:
        if "ema_c1" not in flags:
            $ flags.add("ema_c1")
            $ play_theme("ema")
            sd "Ema is at the bar with her laptop open, glasses on, going through a list. She doesn't look up."
            em "Snag list. A crooked hinge, a missing lamp, a scratch on a table nobody will ever see. I have to send it before the second."
            em "And before you ask: no. Not before nine. I said nine. A woman needs a nap and a think, and I've only had the think."
            menu:
                "\"What did you think about?\"":
                    $ point("ema", 2)
                    em "Whether men your age get better or worse when you make them wait."
                    em "Go away and let me find out."
                "\"Want help thinking?\"" (good=True):
                    $ point("ema", 3)
                    em "{dir}(over her glasses){/dir} That's not thinking, darling. That's the opposite. Nine o'clock."
                "\"Sorry. I'll leave you to it.\"":
                    $ point("ema", 1)
                    em "Don't be sorry. Be back at nine."
            $ spend(10)
        elif "ema_c2" not in flags:
            $ flags.add("ema_c2")
            $ play_theme("ema")
            sd "Ema is lying on a sofa still in its plastic, which crackles every time she breathes, with her eyes closed and her shoes off."
            em "I can hear you. You walk like a man who's been sent to the headmaster."
            em "Come here. Not there. Here."
            sd "She takes his hand without opening her eyes and puts it flat on her stomach, over the green dress, and keeps it there."
            em "Feel that? That's me, not sleeping, because I keep thinking about you. Very annoying. Nine o'clock."
            menu:
                "Lean down and kiss her, once." (good=True):
                    $ point("ema", 3)
                    em "{dir}(eyes still closed){/dir} Cheeky. Nine."
                "\"I'll be here at nine.\"":
                    $ point("ema", 2)
                    em "I know you will."
                "Leave quietly.":
                    $ point("ema", 1)
                    pass
            sd "She lets go of his hand and turns over. The plastic crackles."
            $ spend(10)
        else:
            sd "Ema, without opening her eyes, holds up nine fingers."
            $ spend(5)
        call gift_offer("ema")
        return
    if clock + 30 > FINAL_CALL:
        em "{dir}(from behind the plastic){/dir} You'll miss your plane, darling. Go. Maybe I'll see you on board."
        $ spend(5)
        return
    $ play_theme("ema")
    call gift_offer("ema")
    if points["ema"] < EMA_NEED:
        call ema_not_tonight
        $ spend(10)
        $ play_place(here)
        return
    call ema_2
    $ spend(30)
    $ play_place(here)
    return
