## Layover. The loop: the map (game/systems/ui.rpy), the places, and who is where (game/systems/state.rpy).
## The women's scenes are in game/story/, one file each; Klara's calls in story/klara.rpy; the plane and the
## endings in story/endings.rpy.

## Every launch: the game is for adults only.
label splashscreen:
    scene black
    call screen adult_gate
    return

screen adult_gate():
    modal True
    add Solid("#0b0d1c")
    vbox:
        align (0.5, 0.45) spacing 36 xsize 1160
        text _("Layover") size 96 xalign 0.5 color "#ffffff" bold True
        text _("This game is for adults. It has sexual content, cheating and strong language. Every character in it is an adult: the women you meet are 25, 27 and 29.") size 34 xalign 0.5 text_align 0.5 color "#d8dcf0"
        vbox:
            xalign 0.5 spacing 10
            textbutton _("I am 18 or older") action Return() style "choice_button" text_style "choice_button_text" xsize 720
            textbutton _("Quit") action Quit(confirm=False) style "choice_button" text_style "choice_button_text" xsize 720


label start:
    scene bg_black
    $ quick_menu = True
    $ name = renpy.input(_("Your name? (Enter keeps Luka)"), default="Luka", length=16).strip()
    $ player_name = name or "Luka"
    call intro
    jump hub


## The loop: Klara's messages that are due, the boarding call, the map, the place you picked.
label hub:
    show screen clock_hud
    while True:
        call klara_check
        if clock >= FINAL_CALL:
            jump missed_flight
        if clock >= BOARDING and not boarding_called:
            call boarding_call
        $ renpy.choice_for_skipping()
        if test_route is None:
            call screen airport_map
            $ dest = _return
        else:
            $ dest = test_next_place()
        call visit(dest)
        if "boarded" in flags:
            jump plane


label visit(loc):
    if loc != here:
        $ spend(TRAVEL)
        $ here = loc
    $ renpy.scene()
    $ renpy.show(PLACES[loc][2])
    with dissolve
    $ place_caption(PLACES[loc][0])
    $ play_place(loc)
    if loc == "gate_b12":
        call gate_menu
        return
    $ ws = women_at(loc)
    if ws:
        call woman(ws[0])
    else:
        call expression "place_" + loc
    return


## She is here: her next scene if its window is open, otherwise a short chat.
label woman(w):
    $ loc, ready = where(w)
    if closed(w):
        call expression w + "_closed"
        return
    if not ready:
        call chat(w)
        return
    $ wloc, wstart, wend, wlabel, wcost = next_scene(w)
    if stage[w] == 2 and points[w] < SEX_POINTS:
        call expression w + "_not_tonight"
        $ spend(CHAT_COST)
        return
    if clock + wcost > FINAL_CALL:
        if stage[w] == 2:
            call too_late(w)
            if staying_with != w:
                return
        else:
            th "There isn't time for this any more. Not if I want to be on that plane."
            return
    $ play_theme(w)
    call expression wlabel
    $ spend(wcost)
    if staying_with == w:
        jump expression "stay_" + w
    $ play_place(here)
    return


## Her last scene would run past the final call.
label too_late(w):
    $ wn = WOMAN_NAMES[w]
    th "[wn] looks at the clock on my phone before I do."
    th "If this happens now, I'm not on AW 318. I'm not in Lisbon at midnight. I'm here."
    menu:
        "Then I miss it.":
            $ staying_with = w
        "I can't. Not tonight.":
            th "I say it. She nods like she expected it, and that's somehow worse."
            $ spend(CHAT_COST)
    return


## A short chat when she's here but nothing new can happen yet (or any more). Ten minutes; the first chat at
## each stage is worth a point.
label chat(w):
    $ key = "%s_%d" % (w, stage[w])
    $ play_theme(w)
    call expression "%s_chat_%d" % (w, min(stage[w], 3))
    if key not in chatted and stage[w] >= 1:
        $ chatted.add(key)
        $ point(w)
    $ spend(CHAT_COST)
    $ play_place(here)
    return


label boarding_call:
    $ boarding_called = True
    play sound "audio/sfx/ping.ogg"
    pa "Ladies and gentlemen, flight AW 318 to Lisbon is now boarding at gate B12. The gate closes at twenty past eleven."
    th "Twenty minutes. Twenty minutes is either nothing or everything."
    return


## Gate B12: home base. Wait, call Klara, talk to whoever is sitting here, or board.
label gate_menu:
    $ ws = women_at("gate_b12")
    $ tl = time_left_text()
    menu gate_choice:
        th "Gate B12. The same carpet, the same broken charging socket, the same board: {b}AW 318 · LISBON{/b}. [tl]."
        "Board AW 318" if clock >= BOARDING:
            $ flags.add("boarded")
            return
        "Talk to Morgan" if "morgan" in ws and known("morgan"):
            call woman("morgan")
        "Talk to Kiki" if "kiki" in ws and known("kiki"):
            call woman("kiki")
        "Talk to Simone" if "simone" in ws and known("simone"):
            call woman("simone")
        "Call Klara (15 min)" if "called_klara" not in flags:
            call klara_call_voluntary
        "Ask the gate agent about the plane" if "asked_agent" not in flags:
            $ flags.add("asked_agent")
            agent "Sir. The aircraft is in Frankfurt. The crew are in Frankfurt. The de-icing truck is, I believe, in my nightmares."
            agent "Twenty-three forty. I'd stake my career on it. Which is to say, I wouldn't."
            $ spend(5)
        "Sit and wait (30 min)":
            th "I sit. I scroll. A child two rows over explains Minecraft to his grandmother for half an hour, and she is very patient about it."
            $ spend(30)
        "Leave":
            pass
    return


## The places when there's no one special there.
label place_library:
    th "The quiet zone smells of carpet and other people's paperbacks. A man in a suit is asleep with a book about leadership on his face."
    if "morgan_seen" not in flags:
        th "The armchair by the lamp is empty now."
    $ spend(5)
    return

label place_terrace:
    th "The smokers' terrace. Snow comes in sideways under the heat lamp. Two pilots share a lighter and don't talk."
    menu:
        "Stand in the cold a while (10 min)":
            th "My ears go numb. Somewhere out there a plane lands that isn't mine."
            $ spend(10)
        "Go back in":
            pass
    return

label place_cafe:
    barista "Last batch of croissants. You look like a croissant emergency."
    menu:
        "Flat white and a croissant (10 min)":
            th "The croissant is warm. It's the nicest thing that's happened to me since 17:40."
            $ spend(10)
        "Just looking":
            pass
    return

label place_duty_free:
    th "Duty Free: a canyon of whisky, a skyline of perfume, Toblerones the size of my forearm."
    menu:
        "Buy Klara something (15 min)" if "klara_gift" not in flags:
            th "A silk scarf, blue like the sea in the photos she sends me. It costs more than the flight."
            th "Guilt is a very effective sales assistant."
            $ flags.add("klara_gift")
            $ suspect(-1)
            $ spend(15)
        "Wander out again":
            pass
    return

label place_food_court:
    th "The food court is a choir of fryers. The claw machine in the corner plays the same eight bars of music, forever."
    menu:
        "Ramen (15 min)":
            th "The ramen is aggressively fine. I drink the broth anyway."
            $ spend(15)
        "Keep walking":
            pass
    return

label place_bar:
    barman "Evening. Or whatever this is. What can I get you?"
    menu:
        "A beer (15 min)":
            barman "One beer. Delay prices, I'm afraid. Nine euros, and an apology from the airline, which is free and worth exactly that."
            $ spend(15)
        "Nothing, thanks":
            pass
    return

label place_restroom:
    if evidence:
        th "The mirror is brutal under these lights."
        $ ev = ", ".join(EVIDENCE_TEXT[e] for e in sorted(evidence))
        th "I check myself over: [ev]."
        menu:
            "Clean up properly (10 min)":
                $ evidence.clear()
                th "Wet paper towels, hand soap that smells of hospitals, the hand dryer on my collar. I come out looking like a man who has spent six hours alone with his thoughts."
                $ spend(10)
            "It's fine. Nobody will notice.":
                pass
    else:
        th "I wash my hands and look at myself. I look like someone's boyfriend."
        $ spend(5)
    return

label place_nap_pods:
    th "The sleep pods: a wall of glowing capsules, thirty-five euros an hour, a sign that says {i}Silence please{/i} in eleven languages."
    menu:
        "Rent a pod and nap (30 min)":
            th "I lie in a plastic egg with purple lighting and do not sleep for thirty minutes."
            $ spend(30)
        "Not alone, thanks":
            pass
    return

label place_lounge:
    th "The Aurora Lounge. Fireplace, free champagne, people who look like they're on the phone to their lawyers."
    $ spend(5)
    return

label place_gate_c30:
    th "Gate C30, closed for the night: no lights, no people, the runway bright through the glass."
    $ spend(5)
    return
