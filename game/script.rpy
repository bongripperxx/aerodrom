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
        call airport_check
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
    if here == "gate_b12":
        call women_meet
    return


## The announcements nobody listens to, and the delay board, which keeps finding new reasons.
define AIRPORT_EVENTS = [
    (18 * 60 + 45, "pa_1"),
    (19 * 60 + 25, "pa_2"),
    (20 * 60 + 20, "pa_3"),
    (21 * 60 + 5, "pa_4"),
    (21 * 60 + 45, "pa_5"),
    (22 * 60 + 25, "pa_6"),
    ]
default airport_done = set()

label airport_check:
    python:
        due = [lbl for t, lbl in AIRPORT_EVENTS if t <= clock and lbl not in airport_done]
    ## Only the most recent one plays; the rest happened while you weren't listening.
    if due:
        $ airport_done.update(due)
        call expression due[-1]
    return

label pa_1:
    play sound "audio/sfx/ping.ogg"
    pa "Would the owner of a live lobster in a blue cool box please return to the security checkpoint. Your lobster is fine. He is asking for you."
    return

label pa_2:
    play sound "audio/sfx/ping.ogg"
    pa "Passengers for flight SK 1471 to Oslo: we regret your flight is further delayed due to a goose on the runway. The goose has been asked to leave. The goose has declined."
    return

label pa_3:
    play sound "audio/sfx/ping.ogg"
    pa "AW 318 to Lisbon. The captain has asked us to let you know that the aircraft has left Frankfurt, and that he has found his passport. Thank you for your patience."
    th "He'd lost his passport? Nobody told us he'd lost his passport."
    return

label pa_4:
    play sound "audio/sfx/ping.ogg"
    pa "A reminder that the smokers' terrace is for smoking only. It is not for proposals. We have had three tonight. Please stop."
    return

label pa_5:
    play sound "audio/sfx/ping.ogg"
    pa "Would a Mr. Duarte, from the Pop Con stand, please come to the information desk. Your robots have been reported. Again."
    return

label pa_6:
    play sound "audio/sfx/ping.ogg"
    pa "AW 318 to Lisbon: boarding will begin at twenty-three hundred. The crew have arrived. The crew are eating. The crew would like everyone to know they are also very tired."
    return


## Boarding: whoever you've got close to is at the same gate, at the same time, and they notice each other.
label women_meet:
    python:
        close = [w for w in WOMEN if stage[w] >= 2 and not closed(w)]
    if len(close) < 2:
        return
    sd "The queue for AW 318 forms the way airport queues do: everyone pretending not to rush, everyone rushing."
    if len(close) == 3:
        sd "Morgan, near the front, with her book. Kiki, halfway back, with Señor Bubbles under one arm. Simone, at the priority lane, with nobody in front of her because she has walked through all of them."
        sd "Kiki sees the glitter on his collar. Then the black lipstick. Then she sniffs the air near him, very slowly, and frowns at the smoky perfume."
        ki "...Oh my god."
        sd "Morgan looks up from her book. She looks at Kiki. She looks at Simone. She looks at him."
        mo "Three. Wow. That's not a secret. That's a franchise."
        si "{dir}(without turning round){/dir} I don't share. But I also don't care. Board the plane, everyone."
        ki "Chat would LOSE their minds."
        mo "Don't tell chat."
        ki "I'm not going to tell chat! I'm going to tell my therapist!"
        th "Twenty minutes ago I was a man with a system. Now I'm a man standing very still in a queue."
    elif "morgan" in close and "kiki" in close:
        sd "Morgan and Kiki end up next to each other in the queue. Kiki looks at Morgan's black lipstick. Then at his collar. Then at Morgan again."
        ki "Hi. I love your lipstick. It's on his shirt."
        mo "I love your glitter. It's on his face."
        sd "A long, long pause."
        ki "...Do you want to sit together on the plane and talk about him?"
        mo "Absolutely not. Yes."
    elif "morgan" in close and "simone" in close:
        sd "Simone walks past Morgan to the priority lane, stops, and comes back. She sniffs, delicately, in his direction."
        si "Clove. And black lipstick, on the left side of the collar. You have a type, and it's 'everyone.'"
        mo "{dir}(not looking up from her book){/dir} He likes being told what to do. You'll have noticed."
        si "I did."
        sd "The two of them regard each other for a moment, like two cats on the same wall, and decide on a truce."
    else:
        sd "Kiki bounces up to the priority lane to wave at Simone and stops dead, half a metre away."
        ki "Wait. Is that... Is that the perfume? The dark one? That's what he smells like."
        si "Darling, everyone in this airport smells like me now. I've been very busy."
        ki "I— okay. Okay. That's fair. You're very pretty. I'm going back to my place in the queue."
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


## Security does its rounds. The same guard, every time, finds the same man somewhere he shouldn't be.
default guard_n = 0

label guard_pass:
    $ guard_n += 1
    if guard_n == 1:
        sd "They freeze. The torch beam lingers, then moves on. A radio crackles."
        guard "{dir}(into the radio){/dir} Nothing. Just the snow. Carrying on."
    elif guard_n == 2:
        sd "The torch finds his shoes. Just his shoes. It stays on them for a long second."
        guard "...Evening, sir."
        p "Evening."
        guard "Lovely night for it."
        sd "The beam moves on. The footsteps don't hurry."
    elif guard_n == 3:
        sd "The torch finds his face this time. The guard is the same guard. Of course he is."
        guard "You again."
        p "Me again."
        guard "I've got four hours left on this shift, sir. I'm not paid enough to have seen this. Happy New Year."
    else:
        sd "The torch comes round the corner, finds him, and stops. A long, deep sigh from behind it."
        sd "The guard switches the torch off, turns around, and walks away in the dark."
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

label place_popcon:
    th "The Pop Con booth, shut for the night behind a sagging rope: cardboard robots, a neon sign that says SEE YOU IN LISBON, and a curtain at the back with a hand-written note pinned to it. {i}Cosplay changing. KNOCK!!{/i}"
    $ spend(5)
    return

label place_lounge:
    th "The Aurora Lounge. Fireplace, free champagne, people who look like they're on the phone to their lawyers."
    $ spend(5)
    return

label place_gate_c30:
    th "Gate C30, closed for the night: no lights, no people, the runway bright through the glass."
    $ spend(5)
    return
