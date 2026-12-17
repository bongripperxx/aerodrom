## Ema Novak, 41. Interior architect, divorced, frank, in no mood to pretend. She is the first woman you
## really meet, ten minutes into the delay, and the bait: she takes you to her day room at the transit hotel,
## and just as it's about to happen, Klara calls.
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
    em "Ema."
    call show_profile("ema")
    em "I'm flying to Lisbon to spend New Year's with a man I've decided to leave. I thought I'd do it on the second. Kinder. Now I've got six hours to decide whether I even get on the plane."
    em "So I did what any sensible woman my age does. I booked a day room at the transit hotel. Room 12. It has a bath, a minibar, and no announcements."
    sd "She finishes her wine, stands, and pulls the trench coat closed."
    em "I'm too old to pretend I'm inviting you for the minibar. I'm also too old to ask twice."
    $ flags.add("ema_met")
    menu:
        th "Six hours. Room 12. Klara's champagne in the fridge."
        "Go with her":
            call ema_bait
        "\"I can't. I've got a girlfriend.\"":
            $ flags.add("ema_declined")
            em "Good for you. Honestly. I hope she knows what she's got."
            em "Room 12 is mine until midnight. If you change your mind, it won't be before nine. I'll need a bath and a nap first."
            sd "She walks off towards the transit hotel without looking back. She doesn't need to."
            th "I did a good thing. I'd like a medal. I'd also like to stop thinking about the green dress."
    return


label ema_bait:
    $ here = "hotel"
    $ spend(TRAVEL)
    scene bg_hotel_room with dissolve
    $ play_place("hotel")
    $ play_theme("ema")
    $ place_caption(_("Transit hotel · Room 12"))
    sd "Room 12: a bed made with hospital corners, a window onto the runway and the snow, a lamp she switches on and the overhead light she switches off. She hangs the trench coat on the back of the door."
    em "Sit. Not on the bed, I'm not twenty. The chair."
    sd "She pours two minibar gins into the bathroom glasses and sits on the edge of the bed, facing him, knees almost touching his."
    em "Here's the thing about being forty-one. I don't wait for men to work up the courage. I've done all my waiting."
    em "I want you. Right now, in this room. Do you want me?"
    menu:
        "\"Yes.\"":
            pass
        "\"God. Yes.\"":
            pass
        "\"...I should go.\"":
            $ flags.add("ema_declined")
            em "Then go. No hard feelings. Room 12 until midnight, after nine, if you find your nerve."
            sd "She raises her glass to him as he leaves."
            $ spend(10)
            return
    em "Say it again. I like hearing it."
    p "I want you."
    em "Good boy."

    cg "She takes his glass out of his hand and puts it on the windowsill, then pulls him up out of the chair by his belt. The runway lights blink behind her through the snow."
    cg "She kisses like a woman who has nothing left to prove: slow, then not slow at all. Red lipstick on his mouth, his jaw, his neck. The green dress has a zip down the back, and she turns around so he can find it."
    cg "The dress pools on the carpet. Her hands are already at his belt buckle, unhurried, smiling at how badly his are shaking on her clasp."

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
            sd "When he hangs up, Ema is sitting on the edge of the bed in her slip, lighting a cigarette she knows she can't smoke in here, laughing quietly."
            em "Saved by the girlfriend. I haven't been interrupted by a phone since 2009. I'd almost forgotten how it feels."
            em "Go and be a boyfriend for a while. Room 12 is mine until midnight. Come back after nine, if you want the rest. And leave the phone outside."
            $ mark("red_lipstick")
            $ suspect(-1)
            $ spend(15)
        "Ignore it":
            $ flags.add("ignored_bait")
            $ flags.add("ema_sex")
            sd "He reaches back, finds the phone by feel, and holds the button down until it stops."
            stop sound
            em "Brave. Or stupid. Let's find out which."
            cg "The bed with its hospital corners, undone. She pushes him down onto it and climbs over him, auburn hair falling around both their faces like a curtain."
            cg "She takes her time, because she can. She tells him exactly what she likes, in a low, amused voice, and laughs when he gets it right on the first try."
            cg "Outside, a plane lands in the snow, its lights sweeping across the ceiling. Inside, his phone buzzes on the carpet, again, and again, and neither of them looks at it."
            cg "After. She lies on her stomach across the bed, reading glasses back on, checking her messages. Red lipstick on his chest, his neck, his collar."
            em "Your girlfriend's called four times. She's either very much in love with you, or she knows."
            em "Either way, darling, that's tomorrow's problem. Mine is whether I get on that plane at all."
            $ mark("red_lipstick")
            play sound "audio/sfx/buzz.ogg"
            $ phone_time = clock_text()
            phone "{b}4 missed calls · Klara ❤{/b}\nKlara ❤: ??? why aren't you answering"
            $ phone_time = None
            $ suspect(2)
            $ spend(30)
    scene bg_gate_b12 with dissolve
    $ here = "gate_b12"
    $ spend(TRAVEL)
    $ play_place("gate_b12")
    return


## Room 12 again, from 21:00, if it didn't happen the first time.
label ema_2:
    sd "Room 12. The bath is still steaming. Ema is in a white hotel robe on the bed with the last minibar gin and the TV on mute: fireworks from Sydney, from Tokyo, from places where it's already next year."
    em "You came back. And without the phone in your hand. Look at you, learning."
    em "I've decided, by the way. I'm getting on the plane. I'm going to leave him in person, on the first, like a grown-up. But that's later."
    em "Now. In words. Same as before."
    p "I want you."
    em "Good boy."
    call klara_interrupt("ema")
    cg "The robe falls open. She pulls him into the bath with his shirt still on, and the water goes over the side onto the bathroom floor, and she laughs so hard she has to hold onto him."
    cg "Then the bed, damp sheets, the muted fireworks from Hong Kong flickering across her skin. She's in no hurry at all. Forty-one years of knowing exactly what she wants, and the patience to get it."
    cg "After. She's sitting up against the headboard with her glasses on, doing the crossword on the back of the hotel menu, one foot on his chest."
    em "Seven down. 'Unfaithful, nine letters.' Don't answer that."
    $ flags.add("ema_sex")
    $ mark("red_lipstick")
    return


## The transit hotel on the map.
label place_hotel:
    if "ema_sex" in flags:
        sd "Room 12. A Do Not Disturb sign on the handle, and from inside, the sound of a bath running and Ema singing Sinatra, badly."
        th "I leave her to it."
        $ spend(5)
        return
    if clock < 21 * 60:
        sd "Room 12. A Do Not Disturb sign. From inside, Ema's voice, sleepy:"
        em "After nine, darling. I said after nine. A woman needs her nap."
        $ spend(5)
        return
    if clock + 30 > FINAL_CALL:
        em "{dir}(through the door){/dir} You'll miss your plane, darling. Go. Maybe I'll see you on board."
        $ spend(5)
        return
    $ play_theme("ema")
    call ema_2
    $ spend(30)
    $ play_place(here)
    return
