## Ema Novak, 41. Interior architect, divorced, frank, in no mood to pretend. She is the first woman you
## really meet, ten minutes into the delay, and the bait. Her studio designed the airport's new Skyline Lounge,
## which opens in March; she still has a contractor's key card. She takes you there, through the plastic
## sheeting, and just as it's about to happen, Klara calls.
##   Answer: the moment's gone, Klara is happy, and Ema says come back later (her scene opens at 21:00).
##   Ignore: it happens. Klara doesn't forget: she calls more (story/klara.rpy, klara_x*), she calls in the
##           middle of your later scenes (klara_interrupt), and she asks about six o'clock at arrivals.

label ema_meet:
    sd "Someone sits down in the seat next to him, with two plastic cups of red wine, and holds one out without looking at him."
    em_q "Here. You look like a man who needs airport wine. It's terrible. It's eleven euros. It's New Year's."
    sd "Early forties, auburn waves, a cream trench coat, reading glasses on a thin gold chain. She crosses her legs and the trench coat falls open over a dark green dress that was not chosen for a plane."
    p "Thanks. Are you always this generous with strangers?"
    em_q "Only the ones who've been staring at their phone like it's going to bite them. Girlfriend?"
    menu:
        "\"Is it that obvious?\"":
            em_q "Darling, I was married for eleven years. I can see a guilty man from across a terminal."
        "\"No. Just a long day.\"":
            em_q "Mm. Sure. I was married for eleven years, darling. I know what 'just a long day' looks like."
        "\"Are you always this direct?\" (bold)":
            em_q "Since about thirty-five. It saves a great deal of time. You'll find out."
    em "Ema."
    call show_profile("ema")
    p "[player_name]."
    em "[player_name]. Good. A short name. I like a man I can call across a room."
    sd "She drinks some of the wine, makes a face at it, and drinks some more."

    em "So, [player_name]. What do you do, when you're not sitting at gates looking guilty?"
    menu:
        "\"I sell booking software. To dentists.\"":
            sd "Ema stops with the cup halfway to her mouth."
            em "You're joking."
            p "Appointments, reminders. The text that says 'see you Tuesday.'"
            em "My ex-husband was a dentist. For eleven years your little text messages told me when my own husband was busy."
            em "I used to get them by mistake. He'd booked me in. As a patient. 'Ema Novak, cleaning, 9:15.' That was our marriage, in one text."
            p "I'm so sorry."
            em "Don't be. It was the most honest thing that man ever sent me."
            $ flags.add("ema_dentist")
        "\"Sales.\" (smooth)":
            em "Of course you do. You've got the hands. Always moving, always reassuring."
            em "What do you sell?"
            p "Software. To dentists."
            em "God help me. My ex-husband was a dentist. Your little text messages ran my marriage."
            $ flags.add("ema_dentist")
        "\"Nothing interesting. Tell me about you.\"":
            em "Good move. Men who turn the question round usually either want something or have something to hide."
            em "Which is it with you?"
            p "Can it be both?"
            em "It's always both, darling."

    em "I design interiors. Restaurants, hotels, the occasional rich man's kitchen he never cooks in."
    sd "She points with her cup, down the concourse, to a wall of white hoarding with a printed sign: SKYLINE LOUNGE · OPENING MARCH · WE'RE BUILDING SOMETHING BEAUTIFUL."
    em "And that. Eighteen months of my life. Every lamp, every chair, every stupid little brass hook for your coat. My studio did all of it."
    em "It's finished, more or less. The furniture's in, still in plastic. The airport's waiting for some inspector to sign a piece of paper."
    p "So you're flying out of your own building."
    em "I'm flying out of my own building to spend New Year's with a man I've decided to leave."
    em "He's called Rafael. He has a boat and he calls me 'my girl,' and I'm forty-one, and I've realised I don't want to be anybody's girl."
    em "Same plane as you, darling. AW 318. I watched you read the board. You looked relieved for about one second, and then guilty about it."
    em "I thought I'd do it on the second. Kinder. Now I've got six hours to decide whether I even get on the plane."
    menu:
        "\"Why wait till the second?\"":
            em "Because on the first everybody's hungover and full of promises. You can't leave a man full of promises. It's like kicking a puppy."
            em "On the second, he's just a man with a boat."
        "\"He sounds awful.\"":
            em "He's not awful. That's the problem. Awful is easy. He's nice. He's nice and boring and he thinks women my age should be grateful."
            em "I'm not grateful. I'm hungry."
            sd "She says 'hungry' looking at him over the rim of the plastic cup, and doesn't explain."
        "\"I'd never call you 'my girl.'\" (bold)":
            em "No? What would you call me?"
            p "Ema. Across a room."
            em "{dir}(a slow smile){/dir} Oh, you're good. You're dangerous, actually. I can see why she keeps calling."
            $ flags.add("ema_flirted")

    sd "Her phone buzzes. She looks at it, turns it face down on her knee, and doesn't explain that either."
    em "Here's my problem, [player_name]. Six hours in a terminal I designed, with people I didn't invite, eating sandwiches in my building."
    em "And I have a key card in my pocket to the only quiet room in this airport. Leather sofas, still in their plastic. A bar with nothing in it. A window onto the runway that cost more than my first flat."
    em "Nobody goes in there. Security walks past at ten, if they remember."
    sd "She finishes her wine, stands, and pulls the trench coat closed. The key card is already between two fingers."
    em "I'm too old to pretend I'm inviting you for the view. I'm also too old to ask twice."
    $ flags.add("ema_met")
    menu:
        th "Six hours. A key card. Klara's champagne in the fridge."
        "Go with her":
            call ema_bait
        "\"I can't. I've got a girlfriend.\"":
            $ flags.add("ema_declined")
            em "Good for you. Honestly. I hope she knows what she's got."
            em "I'll be in there anyway. Somebody has to sit on those sofas before the inspector does. If you change your mind, it won't be before nine. I need a nap and a think first."
            sd "She walks off towards the white hoarding, swipes the card, and slips through a gap in the plastic without looking back. She doesn't need to."
            th "I did a good thing. I'd like a medal. I'd also like to stop thinking about the green dress."
    return


label ema_bait:
    $ here = "skyline"
    $ spend(TRAVEL)
    scene bg_skyline with dissolve
    $ play_place("skyline")
    $ play_theme("ema")
    $ place_caption(_("Skyline Lounge · opening March"))
    sd "Behind the hoarding: a long dark room that smells of new carpet and sawdust. Sofas and armchairs in their plastic covers, like ghosts at a party. A brass bar with no bottles. One wall is glass, floor to ceiling, and through it the runway lights burn green and white in the snow."
    sd "She doesn't turn the main lights on. She finds a single work lamp on a tripod and points it at the ceiling, so the whole room glows soft and amber."
    em "Welcome to eighteen months of my life. Mind the cables."
    p "This is incredible."
    em "It is, isn't it? Don't touch the walls, the paint's still curing. Touch anything else."
    sd "She walks along the bar, running one finger over the brass, checking for dust out of habit."
    em "That chair cost four thousand euros. That lamp is from a workshop in Murano. The man who made it is ninety and he cried when I ordered six."
    em "Nobody will notice any of it. They'll come in, eat a croissant, complain about the wifi. That's the job. You make something beautiful and nobody looks up."
    menu:
        "\"I'm looking up.\"":
            em "I can see that. You're looking at me, darling, not the lamp."
            p "You're the better design."
            em "Oh, that's a line. That's a terrible line. Say another one."
            $ flags.add("ema_flirted")
        "\"Does it bother you? That nobody notices?\"":
            em "It used to. Now I just like knowing. I know where everything is and why. That's a kind of power."
            em "Most people don't know why anything is where it is. Including themselves."
        "Walk over and take off her glasses.":
            sd "He takes the reading glasses off her face, folds them, and lets them drop on their gold chain against her chest."
            em "...Well. Somebody's decided to stop being polite."
            $ flags.add("ema_flirted")

    sd "From the back of the bar she produces two crystal glasses, wrapped in tissue paper, and a bottle of gin with a ribbon round its neck."
    em "A present from the contractor. For when we open. I'm opening it early."
    sd "She pours two fingers into each glass and sits on the arm of a sofa still in its plastic, facing him, knees almost touching his."
    em "Here's the thing about being forty-one. I don't wait for men to work up the courage. I've done all my waiting. Eleven years of it."
    em "I want you. Right now, in this room. Do you want me?"
    menu:
        "\"Yes.\"":
            pass
        "\"God. Yes.\"":
            pass
        "\"...I should go.\"":
            $ flags.add("ema_declined")
            em "Then go. No hard feelings. I'll be here after nine, if you find your nerve."
            sd "She raises her glass to him as he slips back out through the plastic."
            $ spend(10)
            jump ema_back_to_gate
    em "Say it again. I like hearing it."
    p "I want you."
    em "Good boy."

    cg "She takes his glass out of his hand and puts it on the bare brass of the bar, then pulls him in by his belt. The runway lights blink behind her through the snow."
    cg "She kisses like a woman who has nothing left to prove: slow, then not slow at all. Red lipstick on his mouth, his jaw, his neck. The green dress has a zip down the back, and she turns around so he can find it."
    cg "She tears the plastic off a long leather daybed with one pull. \"Eleven thousand euros. Never been used.\" The dress pools on the new carpet. Her hands are already at his belt buckle, unhurried, smiling at how badly his are shaking on her clasp."

    play sound "audio/sfx/ringtone.ogg"
    sd "His phone. In his back pocket, against her hand. Ringing."
    th "Klara. Of course it's Klara. Klara, with the sunflower dress, at exactly the worst second of my life."
    em "{dir}(not letting go){/dir} Is that her?"
    $ flags.add("bait_done")
    menu:
        th "It rings, and rings."
        "Answer it":
            stop sound
            $ flags.add("bait_answered")
            kl "Hiii! I just wanted to hear your voice before Ines comes over. Why are you whispering?"
            p "Airport. Everyone's asleep. Everywhere's a library."
            kl "You're sweet. Okay. Champagne, candles, the projector. And the question. I'm nervous about the question, isn't that silly?"
            p "It's not silly."
            kl "Say you love me and go back to your sad sandwich."
            p "I love you."
            sd "When he hangs up, Ema is sitting on the end of the daybed in her slip, lighting a cigarette she knows she can't smoke in here, laughing quietly."
            em "Saved by the girlfriend. I haven't been interrupted by a phone since 2009. I'd almost forgotten how it feels."
            em "No, don't apologise. You answered her. Some part of you still wants to be the man who answers."
            em "Go and be a boyfriend for a while. I'll be here till they throw me out. Come back after nine, if you want the rest. And leave the phone outside."
            sd "She zips him back into his jacket herself, like a mother sending a boy to school, and then kisses him once more, slowly, so he won't think it's motherly."
            $ mark("red_lipstick")
            $ suspect(-1)
            $ spend(15)
        "Ignore it":
            $ flags.add("ignored_bait")
            $ flags.add("ema_sex")
            sd "He reaches back, finds the phone by feel, and holds the button down until it stops."
            stop sound
            em "Brave. Or stupid. Let's find out which."
            cg "The daybed, crackling with the last of its plastic. She pushes him down onto it and climbs over him, auburn hair falling around both their faces like a curtain."
            cg "She takes her time, because she can. She tells him exactly what she likes, in a low, amused voice, and laughs when he gets it right on the first try."
            cg "Outside, a plane lands in the snow, its lights sweeping across the brass bar and the ghost-shaped sofas. Inside, his phone buzzes on the carpet, again, and again, and neither of them looks at it."
            sd "Footsteps, beyond the hoarding. A torch beam slides along the plastic sheeting, slow, and stops."
            call guard_pass
            cg "After. She lies on her stomach across the daybed, reading glasses back on, checking her messages. Red lipstick on his chest, his neck, his collar."
            em "Your girlfriend's called four times. She's either very much in love with you, or she knows."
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
    scene bg_gate_b12 with dissolve
    $ here = "gate_b12"
    $ spend(TRAVEL)
    $ play_place("gate_b12")
    return


## The Skyline Lounge again, from 21:00, if it didn't happen the first time.
label ema_2:
    sd "The Skyline Lounge. The work lamp is still pointed at the ceiling. Ema has taken the plastic off one sofa, kicked off her shoes, and found a way to put the airport's test screens on: a wall of them, showing fireworks from Sydney, from Tokyo, from places where it's already next year."
    em "You came back. And without the phone in your hand. Look at you, learning."
    if "ema_declined" in flags and "bait_done" not in flags:
        em "And you said no at six. I respected that, you know. I respected it for nearly three hours."
        p "So did I."
        em "Mm. And now?"
    em "I've decided, by the way. I'm getting on the plane. I'm going to leave Rafael in person, on the first, like a grown-up. Hungover promises be damned."
    em "But that's later. Sit."
    sd "He sits. She pours the last of the contractor's gin and curls her feet up under her."
    em "Tell me something. When you're with her, Klara, do you think about other women?"
    menu:
        "\"Yes. All the time. I'm not proud of it.\"":
            em "No. You shouldn't be. But you're honest about it, and that's more than most."
            em "My husband thought about other women for eleven years and told me he was thinking about molars."
        "\"No. Only when I'm not with her.\"":
            em "That's a very clever way of saying yes."
        "\"Right now I'm only thinking about you.\" (smooth)":
            em "Of course you are. I'm the only one here, in a very expensive room, with gin."
            em "Still. It's nice to hear."
    em "Now. In words. Same as before."
    p "I want you."
    em "Good boy."
    call klara_interrupt("ema")
    cg "She stands, and the dress goes over her head in one movement, and she stands there in front of the window, the snow and the runway lights behind her, letting him look."
    cg "The daybed again, the last of the plastic crackling under them. The fireworks from Hong Kong flickering across her skin from the wall of screens. She's in no hurry at all. Forty-one years of knowing exactly what she wants, and the patience to get it."
    sd "Somewhere out in the concourse a torch beam swings across the hoarding. She puts one finger on his lips and doesn't stop moving."
    call guard_pass
    cg "After. She's sitting up against the arm of the sofa with her glasses on, doing the crossword in an in-flight magazine, one foot on his chest."
    em "Seven down. 'Unfaithful, nine letters.' Don't answer that."
    $ flags.add("ema_sex")
    $ mark("red_lipstick")
    return


## The Skyline Lounge on the map.
label place_skyline:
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
            p "What did you think about?"
            em "Whether men your age get better or worse when you make them wait."
            em "Go away and let me find out."
            $ spend(10)
        elif "ema_c2" not in flags:
            $ flags.add("ema_c2")
            $ play_theme("ema")
            sd "Ema is lying on a sofa still in its plastic, which crackles every time she breathes, with her eyes closed and her shoes off."
            em "I can hear you. You walk like a man who's been sent to the headmaster."
            em "Come here. Not there. Here."
            sd "She takes his hand without opening her eyes and puts it flat on her stomach, over the green dress, and keeps it there."
            em "Feel that? That's me, not sleeping, because I keep thinking about you. Very annoying. Nine o'clock."
            sd "She lets go of his hand and turns over. The plastic crackles."
            $ spend(10)
        else:
            sd "Ema, without opening her eyes, holds up nine fingers."
            $ spend(5)
        return
    if clock + 30 > FINAL_CALL:
        em "{dir}(from behind the plastic){/dir} You'll miss your plane, darling. Go. Maybe I'll see you on board."
        $ spend(5)
        return
    $ play_theme("ema")
    call ema_2
    $ spend(30)
    $ play_place(here)
    return
