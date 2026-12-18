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
    show screen live_phone
    while True:
        call klara_check
        call women_phone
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
    $ live_with = None
    $ live_noticed = set()
    $ renpy.scene()
    $ renpy.show(PLACES[loc][2])
    with dissolve
    $ place_caption(PLACES[loc][0])
    $ play_place(loc)
    ## A text (or two) may be on its way: it arrives a few seconds into whatever happens here.
    $ live_arm(loc)
    if loc == "gate_b12":
        call gate_menu
        return
    if loc in KIOSKS:
        call kiosk(loc)
        return
    $ ws = women_at(loc)
    if len(ws) == 1:
        call woman(ws[0])
    elif ws:
        call two_here(ws)
    else:
        call expression "place_" + loc
        return
    if loc == "duty_free" and "boarded" not in flags:
        call duty_free_after
    return

## Duty Free with one of them in it: the shelves are still there afterwards.
label duty_free_after:
    if test_route is not None and test_route != "random":
        return
    menu:
        "Browse the shelves (5 min)":
            call shop("duty_free")
        "Leave":
            pass
    return


## More than one of them in the same place. The one who's ready for you (♥) comes first.
define UNMET_NAMES = {"morgan": _("the woman in black"), "kiki": _("the girl in pastel"), "simone": _("the woman in the camel coat")}

label two_here(ws):
    $ pair = "duo_" + "_".join(sorted(ws))
    if len(ws) == 2 and pair not in flags and renpy.has_label(pair) and not any(closed(w) for w in ws):
        $ flags.add(pair)
        call expression pair
    python:
        names = " and ".join((WOMAN_NAMES[w] if known(w) else WOMAN_HINTS[w]) for w in ws)
        items = []
        for w in sorted(ws, key=lambda w: (not where(w)[1], WOMEN.index(w))):
            items.append((_("Go to %s") % (WOMAN_NAMES[w] if known(w) else UNMET_NAMES[w]) + ("  ♥" if where(w)[1] else ""), w))
        items.append((_("Leave them to it"), None))
        renpy.say(th, _("%s, both here, a few metres apart, pretending not to notice each other.") % names, interact=False)
        pick = renpy.display_menu(items)
    if pick:
        call woman(pick)
    else:
        $ spend(5)
    return


## She is here: her next scene if its window is open, otherwise a short chat.
label woman(w):
    $ live_with = w
    if closed(w):
        call expression w + "_closed"
        return
    ## Something from the shops for her? (story/gifts.rpy)
    call gift_offer(w)
    $ loc, ready = where(w)
    if not ready:
        call chat(w)
        return
    $ wloc, wstart, wlabel, wcost = next_scene(w)
    if stage[w] == 2 and points[w] < SEX_NEED[w]:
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
    $ before = stage[w]
    call expression wlabel
    $ spend(wcost)
    if staying_with == w:
        $ live_clear()
        hide screen live_phone
        jump expression "stay_" + w
    if before == 0 and stage[w] == 1:
        $ met_at[w] = clock
        $ last_loc[w] = where(w)[0]
        call got_number(w)
    elif before == 1 and stage[w] == 2:
        $ last_loc[w] = where(w)[0]
        call set_rdv(w)
    elif before == 2 and stage[w] == 3:
        $ rdv.pop(w, None)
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
    pa "Passengers on AW 318 may collect a forty-euro voucher at the gate desk, valid in all shops airside, with our apologies."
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
        menu:
            "\"Kiki. I can explain.\"":
                $ point("kiki", 1)
                ki "Can you? Can you really? Because I would LOVE to hear it. I'd pay to hear it."
            "Look at the floor":
                th "The floor is carpet. The carpet is not on my side."
            "\"Happy New Year?\"":
                ki "Don't you 'Happy New Year' me with somebody's lipstick on your collar."
        sd "Morgan looks up from her book. She looks at Kiki. She looks at Simone. She looks at him."
        mo "Three. Wow. That's not a secret. That's a franchise."
        menu:
            "\"It's more of a loyalty programme.\"":
                $ point("morgan", 1)
                mo "{dir}(the corner of her mouth goes){/dir} Don't make me laugh. I'm trying to be appalled."
            "\"I didn't plan it.\"":
                mo "Nobody plans a franchise. They just keep saying yes."
            "Say nothing. Nothing is safest":
                th "Nothing is not safest. Nothing has never once been safest."
        si "{dir}(without turning round){/dir} I don't share. But I also don't care. Board the plane, everyone."
        ki "Chat would LOSE their minds."
        mo "Don't tell chat."
        ki "I'm not going to tell chat! I'm going to tell my therapist!"
        menu:
            "\"Tell her I said hi.\"":
                $ point("kiki", 1)
                ki "She's going to say hi back, and then she's going to bill me for it."
            "Look at Simone for help":
                si "Don't look at me, darling. I'm the priority lane."
            "Hold out your boarding pass like a white flag":
                agent "Row twenty-three. Godspeed, sir."
        th "Twenty minutes ago I was a man with a system. Now I'm a man standing very still in a queue."
    elif "morgan" in close and "kiki" in close:
        sd "Morgan and Kiki end up next to each other in the queue. Kiki looks at Morgan's black lipstick. Then at his collar. Then at Morgan again."
        ki "Hi. I love your lipstick. It's on his shirt."
        mo "I love your glitter. It's on his face."
        menu:
            "Wipe your face":
                sd "He wipes his face. It makes it worse. Glitter doesn't leave; it relocates."
            "\"Ladies.\"":
                ki "No."
                mo "No."
            "Stand very, very still":
                th "Like with bears. Don't run. Make yourself look big. Don't make eye contact with either bear."
        sd "A long, long pause."
        ki "...Do you want to sit together on the plane and talk about him?"
        mo "Absolutely not. Yes."
    elif "morgan" in close and "simone" in close:
        sd "Simone walks past Morgan to the priority lane, stops, and comes back. She sniffs, delicately, in his direction."
        si "Clove. And black lipstick, on the left side of the collar. You have a type, and it's 'everyone.'"
        menu:
            "\"I can explain the clove.\"":
                si "Please don't. I can smell the explanation from here."
            "\"It's a very inclusive type.\"":
                $ point("simone", 1)
                si "{dir}(one eyebrow){/dir} Charming. Somewhere a lawyer just felt a chill."
            "Look at Morgan":
                th "Morgan doesn't look up. Morgan is enjoying every second of this."
        mo "{dir}(not looking up from her book){/dir} He likes being told what to do. You'll have noticed."
        si "I did."
        sd "The two of them regard each other for a moment, like two cats on the same wall, and decide on a truce."
    else:
        sd "Kiki bounces up to the priority lane to wave at Simone and stops dead, half a metre away."
        ki "Wait. Is that... Is that the perfume? The dark one? That's what he smells like."
        menu:
            "\"It's a very popular perfume.\"":
                ki "It's two hundred euros a bottle. It is NOT popular. I looked it up for chat."
            "\"Kiki—\"":
                ki "Shh. I'm detecting."
            "Smile at Simone and hope":
                sd "Simone gives him the smallest nod, the one she gives waiters who are about to be very useful."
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
        "Talk to the woman in black" if "morgan" in ws and not known("morgan") and not closed("morgan"):
            call woman("morgan")
        "Talk to Kiki" if "kiki" in ws and known("kiki"):
            call woman("kiki")
        "Talk to the girl in pastel" if "kiki" in ws and not known("kiki") and not closed("kiki"):
            call woman("kiki")
        "Talk to Simone" if "simone" in ws and known("simone"):
            call woman("simone")
        "Talk to the woman in the camel coat" if "simone" in ws and not known("simone") and not closed("simone"):
            call woman("simone")
        "Read your messages" if any(inbox[w] for w in WOMEN) and test_route is None:
            call screen phone_inbox
        "Call Klara (15 min)" if "called_klara" not in flags:
            call klara_call_voluntary
        "Collect the airline's €40 voucher" if clock >= 20 * 60 + 20 and "voucher" not in flags:
            $ flags.add("voucher")
            agent "One voucher, forty euros, valid in every shop airside. On behalf of the airline, I'm so sorry, et cetera."
            agent "Spend it on something nice. Not at the bar. Well. Also at the bar."
            $ earn(40, _("the airline's voucher"))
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
        menu:
            "\"Evening.\"":
                guard "Lovely night for it."
            "\"Lovely night for it.\"":
                guard "That's my line, sir. Get your own line."
            "Say nothing and hope shoes can't be recognised":
                guard "I'll remember the shoes, sir."
        sd "The beam moves on. The footsteps don't hurry."
    elif guard_n == 3:
        sd "The torch finds his face this time. The guard is the same guard. Of course he is."
        guard "You again."
        menu:
            "\"Me again.\"":
                pass
            "\"Would you believe I'm lost?\"":
                guard "In a room you need a key card for? I'd believe you're lost, sir. Not geographically."
            "\"Happy New Year?\"":
                guard "Don't. Don't you Happy New Year me."
        guard "I've got four hours left on this shift, sir. I'm not paid enough to have seen this. Happy New Year."
    else:
        sd "The torch comes round the corner, finds him, and stops. A long, deep sigh from behind it."
        sd "The guard switches the torch off, turns around, and walks away in the dark."
    return


## The places when there's no one special there.
## Mira and Ivo, married fifty-two years, flying to their grandson in Lisbon. They watch everyone, and they bet.
init python:
    def couple_bet():
        """Who Mira and Ivo think you're going to end up with."""
        best = max(WOMEN, key=lambda w: (store.stage[w], store.points[w]))
        if store.stage[best] == 0:
            return None
        return best

label place_library:
    if "lib_a" not in flags and "morgan_seen" in flags:
        $ flags.add("lib_a")
        sd "The quiet zone. Morgan's armchair is empty, the reading lamp still on, as if she might come back. In the next chair, an old woman knits something long and red, and doesn't look up."
        sd "Mira, her name is, it says on the luggage tag. She has the face of someone who has watched a great many people do a great many silly things."
        mira "She left ten minutes ago. The one in black. In case you were looking. You were looking."
        menu:
            "\"I was just—\"":
                mira "Of course you were."
            "\"Was I that obvious?\"":
                mira "Young man, I've been married fifty-two years. Everything is obvious."
            "\"Do you know where she went?\"":
                mira "Somewhere with fewer people in it. She doesn't tell me things. I notice them."
        mira "Sit, if you like. I'm making a scarf for my grandson. He's six foot four. It's taking a very long time."
        menu:
            "Sit with her for a while (10 min)":
                sd "He sits. She knits. She tells him about Ivo, her husband, who is somewhere in the food court having his third coffee against doctor's orders. Fifty-two years."
                mira "The secret, people always ask. There's no secret. You just keep choosing the same person, every morning, like an idiot. Even the mornings he snores."
                th "Every morning. I don't even choose Klara every afternoon."
                sd "When he gets up, she presses a ten-euro note into his hand, folded very small."
                mira "For flowers. For the girl in Lisbon. Not for anybody else. I'll know."
                $ earn(10, _("Mira, for flowers for Klara"))
                $ spend(10)
            "\"Another time.\"":
                mira "There's always another time. Until there isn't. Go on."
    else:
        th "The quiet zone smells of carpet and other people's paperbacks. A man in a suit is asleep with a book about leadership on his face."
        if "morgan_seen" not in flags:
            th "The armchair by the lamp is empty now."
        $ spend(5)
    return

label place_terrace:
    if "terr_a" not in flags:
        $ flags.add("terr_a")
        sd "The smokers' terrace. Snow comes in sideways under the heat lamp. Two pilots share a lighter and don't talk. A man in a T-shirt that says GAZ'S LAST STAND is standing at the fence in the snow, without a coat, staring at the runway."
        gaz "Don't mind me, mate. Just having a moment."
        menu:
            "\"You're not wearing a coat.\"":
                gaz "Lost it. Lost the coat, lost the lads, lost my phone for twenty minutes. Found the phone. Not the lads. Not the coat."
            "\"Rough night?\"":
                gaz "Rough? Mate, it's not even seven. Lost the coat, lost the lads. Found my phone. Small wins."
            "Stand next to him and look at the runway too":
                gaz "...Thanks. That's nice. That's a nice thing. Lost my coat. Lost the lads. Didn't lose you, did I."
        gaz "Getting married on the sixth. Lisbon. My stag do's in Lisbon and the wedding's in Lisbon and I've done the maths and I'm going to be hungover for my own wedding."
        menu:
            "Give him your scarf (10 min)":
                sd "He gives Gaz the scarf. Gaz looks at it like he's been knighted."
                gaz "You're a good man. You're a really good man. My Tash would love you. She loves a good man. That's why she's marrying me. I'm working on it."
                th "A good man. I take the compliment like a stolen wallet."
                $ flags.add("gaz_scarf")
                $ spend(10)
            "\"Congratulations.\"":
                gaz "Cheers. Cheers, mate. Honestly. Love her to bits. Scared to death. Is that normal?"
                p "Yes."
                gaz "Good. Good. Because I'm terrified."
    else:
        th "The smokers' terrace. Snow comes in sideways under the heat lamp. Two pilots share a lighter and don't talk."
        menu:
            "Stand in the cold a while (10 min)":
                th "My ears go numb. Somewhere out there a plane lands that isn't mine."
                $ spend(10)
            "Go back in":
                pass
    return

label place_cafe:
    if "cafe_a" not in flags and clock >= 19 * 60:
        $ flags.add("cafe_a")
        barista "You again. The croissant emergency."
        barista "Can I tell you something? Since you look like a man who hears things. That girl with the ring light, earlier. She tipped me twenty euros and told me I had 'main character energy.' Nobody's ever said that to me."
        barista "I'm going to quit. Tomorrow. Open my own place. Because a stranger with pink hair said I had main character energy."
        menu:
            "\"Do it.\"":
                barista "Yeah? Yeah. Okay. Croissant's on the house. Main character tip."
            "\"Maybe sleep on it.\"":
                barista "That's what my mum says. You sound like my mum. Croissant's still on the house. Sorry about your mum voice."
        $ spend(10)
        return
    barista "Last batch of croissants. You look like a croissant emergency."
    menu:
        "Flat white and a croissant, €6 (10 min)" if money >= 6:
            $ pay(6)
            th "The croissant is warm. It's the nicest thing that's happened to me since 17:40."
            $ spend(10)
        "Just looking":
            pass
    return

label place_duty_free:
    if "df_a" not in flags:
        $ flags.add("df_a")
        sd "In the perfume aisle, a man in a GAZ'S LAST STAND T-shirt is holding two identical bottles, one in each hand, like a man defusing a bomb."
        gaz "Mate. Mate. You'll know. For my fiancée. Tash. She's... she's sort of, you know. Classy but fun. Which one?"
        menu:
            "\"The one she already wears.\"":
                gaz "...She already wears one. She does! It's on the bathroom shelf! It's got a gold lid!"
                sd "He runs off down the aisle to look for a gold lid, transformed."
                gaz "{dir}(from three aisles away){/dir} YOU'RE A GENIUS."
                sd "A minute later he's back, out of breath, and stuffs a twenty into his jacket pocket before he can say no."
                gaz "For the advice. No arguing. You saved my marriage and I'm not even married yet."
                $ earn(20, _("Gaz, for the perfume advice"))
            "Point at the left one":
                gaz "Left one. Right. Yeah. Classy but fun. Done. Cheers, mate."
        $ spend(5)
    th "Duty Free: a canyon of whisky, a skyline of perfume, chocolate the size of my forearm."
    menu:
        "Browse the shelves (5 min)":
            call shop("duty_free")
            if "scarf" in bought and "scarf_said" not in flags:
                $ flags.add("scarf_said")
                th "A silk scarf, blue like the sea in the photos she sends me. It cost more than the flight."
                th "Guilt is a very effective sales assistant."
        "Wander out again":
            pass
    return

label place_food_court:
    $ bet = couple_bet()
    if "fc_a" not in flags:
        $ flags.add("fc_a")
        sd "At a table by the noodle bar, an old man in a tweed cap is eating a churro with the focus of a surgeon. A paper cup of coffee in front of him. Two empty cups beside it."
        ivo "Don't tell my wife. Third coffee. She thinks I'm on my first. She's in the library knitting a scarf the size of the Danube."
        ivo "Ivo. Married fifty-two years. You'll want to know the secret. Everybody does."
        menu:
            "\"What's the secret?\"":
                ivo "Lie about the coffee. Never about anything else. That's it. That's fifty-two years."
                th "Never about anything else. I file that away somewhere I won't look at it."
            "\"I wasn't going to ask.\"":
                ivo "No, you look like a man who already thinks he knows. They're the ones who should ask."
        $ spend(10)
        return
    if "fc_b" not in flags and bet:
        $ flags.add("fc_b")
        $ bn = WOMAN_NAMES[bet]
        sd "Ivo again, now with Mira beside him, the red scarf across both their laps. They stop talking when he comes past, in the specific way of people who were just talking about him."
        mira "Go on, Ivo. Ask him."
        ivo "We've got a bet on. Mira and I. Twenty euros. Who you're going to end up with tonight."
        mira "I said [bn]. Ivo said the girl in Lisbon. He's a romantic."
        ivo "I'm not a romantic. I just think a man who keeps looking at his phone like that hasn't decided yet."
        menu:
            "\"Klara. The girl in Lisbon.\"":
                ivo "Ha! Twenty euros, Mira."
                mira "He hasn't landed yet, Ivo. Keep your money in your pocket."
                sd "Ivo pays up anyway, and slides half of it across the table."
                ivo "Your commission. Don't spend it on the wrong girl."
                $ earn(10, _("Ivo's commission"))
            "\"I don't know yet.\"":
                mira "That's the most honest thing you've said since you walked in. Ivo, nobody wins yet."
            "\"Don't bet on me.\"":
                mira "Everyone's always betting on everyone, love. That's what airports are for."
        $ spend(10)
        return
    th "The food court is a choir of fryers. The claw machine in the corner plays the same eight bars of music, forever."
    menu:
        "Ramen, €14 (15 min)" if money >= 14:
            $ pay(14)
            th "The ramen is aggressively fine. I drink the broth anyway."
            $ spend(15)
        "Keep walking":
            pass
    return

label place_bar:
    if "bar_a" not in flags:
        $ flags.add("bar_a")
        sd "The Runway Bar. On the stool where Simone sat, a man in a pilot's uniform with the jacket unbuttoned and the hat on the bar, upside down, like a begging bowl."
        pilot "Off duty. Before you ask. Different airline. I'm going home as a passenger, like a civilian. It's humiliating."
        pilot "Do you know how many hours I've flown? Eleven thousand. Do you know how many times I've been delayed as a passenger? Every single time. It's personal. The sky hates me when I'm not driving."
        pilot "Can I tell you a secret about the lavatories on the A321?"
        menu:
            "\"Please don't.\"":
                pilot "Fair. Fair. Very sensible. Most people don't want to know."
            "\"Go on.\"":
                pilot "The rear ones are bigger than the front ones. By about four centimetres. And the crew can't hear a thing back there over the engines. Not that you need to know that. Why would you need to know that."
                th "Why would I need to know that."
                $ flags.add("pilot_tip")
        $ spend(10)
        return
    barman "Evening. Or whatever this is. What can I get you?"
    menu:
        "A beer, €9 (15 min)" if money >= 9:
            $ pay(9)
            barman "One beer. Delay prices, I'm afraid. Nine euros, and an apology from the airline, which is free and worth exactly that."
            $ spend(15)
        "\"How's your night, Deano?\"" if "deano_a" not in flags:
            $ flags.add("deano_a")
            barman "My night? Nobody asks about my night."
            barman "My night is three hundred stranded people, a stag party that's ordered forty Jägerbombs, a woman in a camel coat who sent back a martini because the olive was 'emotionally wrong,' and a pilot who won't leave."
            barman "And my shift ends at two. So, you know. Living the dream. Thanks for asking. Really."
            $ spend(5)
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
