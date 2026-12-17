## The plane, the Mile High Club, Lisbon arrivals, and the endings.

## Who's on the plane and up for the lavatory: everyone you slept with, and anyone you got as far as a kiss
## with who likes you enough (3 points).
init python:
    def mile_candidates():
        return [w for w in WOMEN if not closed(w) and (store.stage[w] >= 3 or (store.stage[w] == 2 and store.points[w] >= 3))]


label plane:
    hide screen clock_hud
    $ quick_menu = True
    scene bg_plane_cabin with fade
    $ play_place("plane")
    $ music_off(2.0)
    $ place_caption(_("AW 318 · Seat 23C"))
    sd "The cabin smells of de-icer and someone's egg sandwich. Seat 23C, an aisle."
    if stage["morgan"] >= 1 and not closed("morgan"):
        sd "23D, the window, is Morgan, already reading, boots off."
        mo "Of course. Of course it's you."
    if stage["simone"] >= 1 and not closed("simone"):
        sd "Up front, through the gap in the business-class curtain: a camel coat being hung up by a flight attendant who looks slightly afraid of it."
    if stage["kiki"] >= 1 and not closed("kiki"):
        sd "Somewhere behind him, row 31, a phone with a hundred charms on it, and a voice whispering \"chat, chat, we're MOVING.\""
    $ clock = DEPARTURE
    sd "At 23:41 the engines go up, the snow streams sideways past the window, and the airport falls away underneath them, a long glass box full of light."

    captain "Good evening from the flight deck. Sorry for the wait, folks. We'll be at cruising altitude over Belgium in about twenty minutes, which means midnight happens up here with us. The crew will be round with something fizzy."
    $ clock = 24 * 60
    sd "Midnight. The whole cabin counts down out loud, badly, from ten. Somebody's baby cries on 'one'. Rui, the flight attendant, pops a bottle of cava in the galley and everyone cheers."
    fa "Feliz Ano Novo, everyone. Happy New Year. Please remain seated, unless it's an emergency."

    $ cands = mile_candidates()
    if cands:
        call mile_choose(cands)
    else:
        th "Midnight at thirty-five thousand feet, with a plastic cup of cava, between a stranger and the aisle."
        th "Happy New Year, [player_name]."

    ## Before landing: tell Klara or don't.
    $ clock = 25 * 60 + 15
    sd "One in the morning. The cabin lights come down. Over the Bay of Biscay, the phone gets one bar of wifi he paid nine euros for."
    phone "{b}Klara ❤{/b}\nHAPPY NEW YEAR 🎆🎆 I'm at arrivals early with a sign. Hurry up. I still have the question 💛"
    menu:
        th "Two hours from now she'll be hugging me."
        "Tell her everything, now, before you land":
            $ flags.add("confessed")
            sd "He types for twenty minutes. Every dentist, every gym, every airport. He doesn't delete any of it."
            phone "{b}You{/b}\n...I'm telling you now because you deserve to hear it before you hug me. I'm sorry. I'm so sorry, Klara."
            sd "Delivered. Read. No reply."
        "Say nothing":
            th "She doesn't need to know. That's what I tell myself. I'm very good at telling myself things."
    jump arrivals


label mile_choose(cands):
    th "My phone buzzes in my lap."
    python:
        texts = {
            "morgan": _("{b}Morgan{/b} (23D, right next to me, not looking at me)\nLavatory. Two minutes. Don't make me ask twice. I'm asking twice."),
            "kiki": _("{b}Kiki 💗{/b}\nok this is insane but. rear lavatory?? 2 min?? I've never and I want to say I have"),
            "simone": _("{b}Simone{/b}\nForward lavatory. Two minutes. I've told the crew I'm feeling unwell. Be convincing."),
            }
    $ i = 0
    while i < len(cands):
        $ phone_text = texts[cands[i]]
        phone "[phone_text]"
        $ i += 1
    $ triple_ok = len(cands) == 3 and all(stage[w] >= 3 for w in WOMEN)
    menu:
        th "The fasten seatbelt sign goes off with a soft ding, like a dare."
        "All three. It's New Year's." if triple_ok:
            call mile_triple
        "Go to Morgan" if "morgan" in cands:
            call mile_morgan
        "Go to Kiki" if "kiki" in cands:
            call mile_kiki
        "Go to Simone" if "simone" in cands:
            call mile_simone
        "Stay in your seat":
            th "I stay in 23C with my plastic cup and look at the dark, and for once I don't do the thing."
            return
    if "mile_triple" not in endings_this_run:
        $ unlock_ending("mile_high")
    return


label mile_morgan:
    scene bg_plane_lavatory with dissolve
    sd "Morgan gets up first. A minute later, he follows. The lock clicks. The sign outside flips to OCCUPIED."
    mo "Say it."
    p "Yes."
    cg "A space the size of a wardrobe. Her back against the tiny mirror, his hands braced on the walls, both of them trying very hard not to laugh at the vacuum flush going off next door."
    cg "Turbulence. She grabs his shirt, and then doesn't let go of it, and the plane drops a hundred feet and neither of them notices."
    sd "Somebody knocks. Rui."
    fa "Everything all right in there?"
    mo "{dir}(perfectly calm){/dir} Fine. Air sickness. Very sick. Both of us."
    $ set_stage("morgan", 3)
    $ mark("lipstick")
    scene bg_plane_cabin with dissolve
    sd "Back in 23D, she opens her book. He catches her smiling at chapter twenty-one."
    return

label mile_kiki:
    scene bg_plane_lavatory with dissolve
    sd "Rear lavatory. She's already inside when he knocks the knock they agreed (shave and a haircut, she insisted)."
    ki "Okay. Okay okay okay. We're doing this. Say yes."
    p "Yes."
    ki "Pineapple's still the word."
    cg "Her lilac hair flattened against the ceiling, Señor Bubbles nowhere, glitter everywhere. They laugh so hard at the tiny sink that they have to stop and start again."
    cg "Then they don't laugh. The engines are loud enough to cover anything. That turns out to be important."
    sd "Somebody knocks. Rui."
    fa "Sir? Madam? It's been eleven minutes."
    ki "Eleven? Oh my god. Coming. I mean— we're coming out. Exiting. Bye."
    $ set_stage("kiki", 3)
    $ mark("glitter")
    scene bg_plane_cabin with dissolve
    sd "Back in his seat, his phone buzzes: a photo of the lavatory sign, OCCUPIED, with seventeen sparkle emojis."
    return

label mile_simone:
    scene bg_plane_lavatory with dissolve
    sd "The forward lavatory, past the curtain, where a man in economy is not technically allowed to go. Rui looks at him. Rui looks at the curtain. Rui decides he didn't see anything."
    si "In words."
    p "I want you. Here. Now."
    si "Good."
    cg "Her hand over his mouth. The business-class lavatory has a real orchid in a little vase. It doesn't survive."
    cg "Her heels on the sink, her curls brushing the ceiling, her voice in his ear giving instructions, very low and very clear."
    sd "When she opens the door, she's perfect again. He is not."
    si "You were never here."
    $ set_stage("simone", 3)
    $ mark("perfume")
    scene bg_plane_cabin with dissolve
    return


label mile_triple:
    th "Three messages. One plane. Two hours to Lisbon."
    call mile_morgan
    sd "Twenty minutes later."
    call mile_kiki
    sd "After the drinks trolley."
    call mile_simone
    scene bg_plane_cabin with dissolve
    sd "Over the Bay of Biscay, Rui stops at 23C with the trolley, takes a little enamel pin from his apron pocket, and puts it on his tray without a word: a tiny pair of gold wings, and the letters MHC."
    fa "Three times in one flight, sir. That's a company record. We're all very tired."
    $ unlock_ending("mile_triple")
    return


label arrivals:
    scene bg_arrivals with fade
    $ play_place("arrivals")
    $ place_caption(_("Lisbon · Arrivals · 02:31"))
    sd "Arrivals at half past two in the morning: a cleaner, a taxi driver asleep on his sign, and Klara at the bottom of the escalator in a yellow coat, holding a cardboard sign."
    sd "The sign says LIAR. With a heart."

    ## What's still on you counts at the hug.
    python:
        hug_evidence = sorted(evidence)
        hug_found = len(hug_evidence)
        suspicion += hug_found

    if "confessed" in flags:
        jump end_clean_break
    if suspicion >= CAUGHT_AT:
        jump end_caught
    if sex_count() > 0:
        jump end_got_away
    ## Nobody at the airport (kisses don't count): the secret ending.
    jump end_secret_klara


label end_clean_break:
    sd "She's still there. He didn't think she would be."
    sd "The LIAR sign is face down on the floor. She has a sports bag at her feet: his things, from her flat. His toothbrush. The hoodie he left in August."
    kl "I wanted to hear it to my face. Since you finally managed to tell me."
    p "Klara—"
    kl "I was going to ask you to move here. That was the question at midnight. I had a key cut. It's in the bag, actually. You can keep it. It's a souvenir."
    kl "Thank you for telling me. Really. It's the first true thing you've given me in a year."
    sd "She hugs him, very briefly, the way you hug someone at a funeral, and walks out into the Lisbon night in her yellow coat."
    $ best = max(WOMEN, key=lambda w: (stage[w], points[w]))
    if stage[best] >= 2 and not closed(best):
        play sound "audio/sfx/buzz.ogg"
        if best == "morgan":
            phone "{b}Morgan{/b}\nI saw. Sorry. Not sorry. I'm at the taxi rank being furious at Lisbon. Come and be furious with me."
        elif best == "kiki":
            phone "{b}Kiki 💗{/b}\nhey. I saw. you ok? Pop Con has a spare badge and Señor Bubbles has a spare seat in my taxi. no pressure. some pressure."
        else:
            phone "{b}Simone{/b}\nThe party's still going. Rooftop, Alfama. Champagne's on me. Don't fall in love with me."
    $ unlock_ending("clean_break")
    jump game_end


label end_caught:
    sd "She doesn't run to him. She waits for him to come to her. Then she turns the sign around."
    sd "On the back, in marker: SO WHO WAS IT?"
    if hug_found:
        $ ev = ", ".join(EVIDENCE_TEXT[e] for e in hug_evidence)
        kl "You've got [ev]. You didn't even check. That's the part I can't get over. You didn't even check."
    if "on_stream" in flags:
        kl "Marta made me watch the clip four times. You looked happy. You haven't looked like that on FaceTime since spring."
    if "ignored_bait" in flags:
        kl "Six o'clock. Three calls. Declined, declined, declined. You know what I did? I opened the app that shows where your phone is. The transit hotel, [player_name]. Room 12. For forty minutes."
    kl "I've known for a while, I think. I just wanted one nice New Year first."
    kl "I was going to ask you to move here. I'm not going to ask."
    sd "She hands him a bottle of champagne, still cold, a bow on it."
    kl "Happy New Year, [player_name]. Get a taxi. Not with me."
    $ unlock_ending("caught")
    jump game_end


label end_got_away:
    sd "She runs at him. She hugs him so hard his ribs creak. She smells like oranges and the cold."
    kl "Happy New Year, liar."
    p "Happy New Year."
    if "ignored_bait" in flags:
        kl "You still owe me an explanation for six o'clock. I'm going to get it out of you. Slowly. Over many years."
    kl "Okay. The question. I've been holding it in for two weeks, I'm going to explode."
    kl "Move here. Live with me. Lisbon. Me. The neighbour's cat who opens the fridge. Say yes."
    menu:
        "\"Yes.\"":
            kl "YES. Okay. Okay! I'm crying in an airport. This is fine."
        "\"Can I think about it?\"":
            kl "...Sure. Think in the taxi. Out loud. With me."
    sd "In the taxi, Klara asleep on his shoulder, his phone buzzes in his pocket."
    if had_sex("simone"):
        phone "{b}Simone{/b}\nRooftop, Alfama, until six. Lisbon is a very small city."
    if had_sex("kiki"):
        phone "{b}Kiki 💗{/b}\nhappy new year!! Pop Con, day pass, my treat 💖 Señor Bubbles says hi"
    if "ema_sex" in flags:
        phone "{b}Ema{/b}\nI left him. On the first, like a grown-up. Lisbon's a small city, darling. Room 12 was nice."
    if had_sex("morgan"):
        phone "{b}Morgan{/b}\nMy sister lives four streets from the address on your luggage tag. Small city. Happy New Year, liar."
    th "Lisbon is a very small city."
    $ unlock_ending("got_away")
    jump game_end


label end_secret_klara:
    sd "She runs at him. She hugs him so hard his ribs creak. She smells like oranges and the cold."
    kl "Happy New Year, liar."
    p "Happy New Year, Klara."
    sd "She holds him at arm's length and looks him up and down, the way she looks at a building to see if it's still standing after an earthquake."
    kl "You look... like you. Just you. Tired and crumpled and mine."
    if "ignored_bait" in flags:
        kl "And you still owe me an explanation for six o'clock."
        p "I fell asleep. I swear. I was a very good boy all evening."
        kl "Mm. We'll see."
    th "Six hours. A whole airport. And nothing. Nothing I'd have to wash off before she hugged me."
    th "I don't know what to call that. I think it might be the first honest thing I've done this year."

    scene bg_black with fade
    $ place_caption(_("Alfama · Klara's flat · 03:10"))
    sd "Her flat at three in the morning: candles burnt down to stubs, the projector still throwing the frozen last frame of the fireworks across the living-room wall, two champagne glasses waiting on the table."
    kl "I had a whole speech. It's gone. Two hours in an arrivals hall and the speech is gone."
    kl "So, short version. Fourteen months of FaceTime is enough. I don't want a boyfriend in another country. I want you here."
    kl "Move here. Live with me. That's the question."
    menu:
        th "The candles. Her. The fireworks frozen on the wall."
        "\"Yes.\"":
            kl "Yes?"
            p "Yes."
        "\"Yes. And I have a lot to tell you. But yes.\"":
            kl "Tell me tomorrow. Tonight you just say yes."
            p "Yes."
    kl "Good. Then come here. I've been waiting six hours longer than I planned."
    kl "Say it. I want to hear it out loud, not through a phone."
    p "I want you. I've missed you every single day."
    kl "I know. Me too."

    cg "She undoes the yellow coat slowly, watching his face. Black lace underneath, exactly the photo she sent at quarter past ten, and a grin that says she's been planning this since October."
    cg "Fourteen months of goodnights through a screen, all at once. Her hands in his hair, the sofa too small, both of them laughing when the champagne glass goes over and neither of them stopping."
    cg "The projector's light across both of them, frozen fireworks on her skin. She says his name like she did the very first time, and for once he isn't anywhere else in his head."
    cg "After. Tangled on the sofa under a blanket, the candles out, the sky over the river going grey. She's asleep on his chest, one hand still holding his shirt like he might leave."
    th "My phone buzzes once on the floor. Dentist, probably. Or the gym."
    th "I reach down, and for the first time, I delete the number instead of the message."
    $ unlock_ending("secret_klara")
    jump game_end


## The gate closed and you weren't at it, and you weren't with anyone.
label missed_flight:
    hide screen clock_hud
    scene bg_gate_b12 with fade
    $ play_place("gate_b12")
    sd "Gate B12. The desk is empty. The board says AW 318 · DEPARTED."
    agent "Sir. I'm so sorry. The gate closed at twenty past. I called your name. Twice. With feeling."
    $ clock = 24 * 60
    sd "Midnight. He lies across three seats with his jacket over his face. Far away, outside the glass, fireworks go up over a city he isn't in."
    play sound "audio/sfx/ringtone.ogg"
    th "Klara. From a rooftop in Lisbon. Probably with a projector."
    menu:
        "Answer, and tell her everything":
            stop sound
            kl "Happy New Year! Are you over France?"
            p "Klara. I missed it. And I need to tell you why, and it isn't just tonight."
            sd "He tells her. It takes a long time. On the other end, the fireworks stop, and she doesn't hang up until he's finished."
            kl "Happy New Year, [player_name]."
            $ unlock_ending("clean_break")
        "Let it ring":
            sd "He lets it ring. The cleaner hums Auld Lang Syne, slightly wrong, and mops around his shoes."
            stop sound
    $ unlock_ending("stranded")
    jump game_end


## The end card for every ending, then back to the main menu.
label game_end:
    hide screen clock_hud
    $ quick_menu = False
    $ music_off(3.0)
    stop ambience fadeout 3.0
    scene black with fade
    show screen end_card
    with Dissolve(1.0)
    pause
    hide screen end_card
    with Dissolve(1.0)
    $ renpy.full_restart()
