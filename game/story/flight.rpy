## After midnight on AW 318: each of them texts you on her own, you plan the night on the phone, and then it
## happens, or it doesn't. The rules are in systems/flightplan.rpy; the lavatory scenes are in story/endings.rpy.

## What each of them texts first: where, her rule, and one more rule when there's somebody else on the plane.
define FLIGHT_ASK = {
    "morgan": (
        _("Lavatory. The rear one. You pick the time."),
        _("Not while the trolley's in the aisle. I'm not climbing over a drinks trolley in these boots."),
        _("And not straight from somebody else. I'll smell it, and I won't bother."),
        ),
    "kiki": (
        _("ok this is insane but. rear lavatory?? you pick when!!"),
        _("before 1 though 🥱 I've been awake since yesterday morning and I WILL pass out on Señor Bubbles"),
        _("also not straight after Simone pls. you'll smell like her perfume and I'll cry"),
        ),
    "simone": (
        _("Forward lavatory, past the curtain. Name a time."),
        _("After my supper. They serve it at half past twelve, and I have earned it."),
        None,
        ),
    }

## Her answer to a time, to a changed time, and to "not tonight".
define FLIGHT_ACK = {
    "morgan": (_("Fine. Don't be late."), _("Make up your mind."), _("Fine. More book for me.")),
    "kiki": (_("OK!!! 🫡 setting an alarm"), _("ok ok ok changing my alarm"), _("oh. ok 🥲 no that's fine!! that's so fine")),
    "simone": (_("Noted."), _("Noted. Don't make a habit of it."), _("Your loss.")),
    }

## When it went wrong because of the time: one more try.
define FLIGHT_RETRY = {
    "morgan": {
        "trolley": _("I stood outside a lavatory for fifteen minutes like a ghost. The trolley. Really. One more time. Pick properly."),
        "double": _("Age before glitter, apparently. Fine. One more time. Pick a time that's mine."),
        },
    "kiki": {
        "trolley": _("the trolley ATE you?? 😭 ok. one more try. when??"),
        "double": _("it's fine!! I'm fine!! one more try?? just me this time??"),
        },
    "simone": {
        "trolley": _("I could see the trolley from here. Poor planning. One more chance."),
        "queue": _("I said after supper. Six people in socks just watched me wait for nothing. One more chance."),
        "supper": _("I'm eating. I said after supper. Try again."),
        "double": _("I watched you turn round at the curtain. Bold. One more chance, and I don't ask twice."),
        },
    }

## A second miss, or no time left.
define FLIGHT_GONE = {
    "morgan": _("Never mind. Some windows close."),
    "kiki": _("it's ok. it's fine. 🥲 see you in Lisbon I guess"),
    "simone": _("Your loss. Enjoy economy."),
    }

## You chose "Leave it".
define FLIGHT_LEFT = {
    "morgan": _("Good. I'd have said no anyway. I wouldn't have."),
    "kiki": _("ok 🥲 rain check. a Lisbon rain check"),
    "simone": _("Then I'll finish the champagne. All of it."),
    }


label mile_plan(cands):
    fa "Ladies and gentlemen, a few things for the night. The seatbelt sign goes off at about ten past."
    fa "The drinks trolley comes through from twenty-five past until about ten to one, so please keep the aisle clear while it's out. Business class, supper is at half past."
    fa "The wifi comes on at a quarter past one. It's nine euros. I'm sorry. And the seatbelt sign goes back on for landing at a quarter to two. Thank you."
    $ flight_setup(cands)
    if len(cands) == 1:
        th "My phone buzzes in my lap."
    elif len(cands) == 2:
        th "My phone buzzes in my lap. Then again, a different buzz, from a different direction."
    else:
        th "My phone buzzes in my lap. Then again. Then again. Three names, three chats, one phone."
    if in_test():
        $ flight_plan.update(flight_test_plan(cands))
    else:
        call screen flight_phone(cands)
    th "Phone face down on the tray table. The plan is the plan."
    call mile_flight(cands)
    return


## The flight, slot by slot.
label mile_flight(cands):
    $ fi = 0
    while fi < len(FLIGHT_SLOTS):
        $ ft = FLIGHT_SLOTS[fi]
        $ fi += 1
        $ ftime = flight_time(ft)
        $ clock = 24 * 60 + ft
        $ booked = [w for w in cands if flight_plan.get(w) == ft and w not in flight_done and w not in flight_out]
        $ fothers = []
        if booked:
            if len(booked) > 1:
                call flight_double(booked, ft)
                $ fw = _return
                $ fothers = [w for w in booked if w != fw]
            else:
                $ fw = booked[0]
            $ fwhy = flight_problem(fw, ft, flight_done)
            if fwhy is None:
                call flight_go(fw, ft)
            elif fwhy in FLIGHT_HARD:
                $ flight_out.add(fw)
                call expression "flight_" + fwhy + "_" + fw
            else:
                call flight_mishap(fw, ft, fwhy)
                call flight_missed(fw, fwhy, ft)
            while fothers:
                $ fo = fothers.pop(0)
                call flight_missed(fo, "double", ft)
        elif ft == 30:
            sd "00:30. The drinks trolley comes down the aisle like a glacier. He gets a cup of tea he didn't ask for and a packet of pretzels."
        if ft == FLIGHT_WIFI:
            call flight_klara(flight_lav_at == ft)
    call flight_landing(cands)
    return


label flight_go(w, ft):
    if ft == 10:
        sd "00:10. The seatbelt sign goes off with a soft ding, like a dare."
    elif ft == 50:
        sd "00:50. The trolley rattles back into the galley. The aisle is a road again."
    elif ft == 75:
        sd "01:15. The cabin lights go down to a blue glow. Half the plane is asleep."
    else:
        sd "01:30. Fifteen minutes until the seatbelt sign comes back on for landing."
    $ flight_lav_at = ft
    call expression "mile_" + w
    $ flight_done.append(w)
    return


## Two (or three) at the same time: pick one, there and then.
label flight_double(booked, ft):
    $ fbest = flight_double_best(booked, ft)
    if len(booked) == 3:
        sd "[ftime]. Morgan closes her book. Kiki unbuckles. At the front, the business-class curtain twitches. Three phones in three seats light up with the same name."
        th "There's a word for this. The word is 'idiot'."
    elif "simone" in booked:
        $ fname = WOMAN_NAMES[[w for w in booked if w != "simone"][0]]
        sd "[ftime]. [fname] gets up and heads for the back of the plane. At the front, the business-class curtain twitches, and a hand with a red nail beckons once."
        th "One plane. Two ends. One of me."
    else:
        sd "[ftime]. Morgan closes her book. Kiki unbuckles. They stand up at exactly the same moment, and row 23 empties like a fire drill."
        sd "They get to the rear lavatory together and stop, one on each side of the door, like bookends."
        ki "...Oh no. Did he—"
        mo "He did."
        menu:
            "\"I can explain.\"":
                mo "You can't. Nobody can. Scientists will try."
            "\"Ladies. One at a time?\"":
                ki "ONE AT A TIME??"
            "Smile, and hope":
                ki "Don't smile. Why is he smiling? Morgan, why is he smiling?"
        ki "Both of us. Same time. Same lavatory."
        mo "It's almost impressive. It isn't."
        th "I had a plan. The plan had a bug."
    menu:
        th "Who?"
        "Morgan" (good=(fbest == "morgan")) if "morgan" in booked:
            return "morgan"
        "Kiki" (good=(fbest == "kiki")) if "kiki" in booked:
            return "kiki"
        "Simone" (good=(fbest == "simone")) if "simone" in booked:
            return "simone"
    return booked[0]


## The time was wrong.
label flight_mishap(w, ft, why):
    $ fname = WOMAN_NAMES[w]
    if why == "trolley":
        sd "[ftime]. He gets as far as standing up. The drinks trolley is wedged in the aisle right beside row 23: Rui behind it, a colleague in front, and a wall of tiny bottles between him and the rest of the plane."
        fa "Chicken or pasta, sir? Sir. Sit down, please. Sir."
        th "Somewhere past the trolley, [fname] is standing outside a lavatory, waiting for a man who is choosing pasta."
    elif why == "queue":
        sd "[ftime]. The seatbelt sign goes off and the business-class curtain twitches. Through the gap: a queue of six people in socks outside the forward lavatory, every one of whom drank to midnight."
        sd "Simone is at the back of it. She looks at him down the whole length of the plane. The look says: I said after supper."
    else:
        sd "[ftime]. Through the gap in the curtain, Simone is halfway through supper: something with lobster in it, and a glass of her own house's champagne."
        sd "Her phone lights up on the tray with his name. She turns it face down without looking at it."
    return


## After a miss: one more try at a later time, or she's done.
label flight_missed(w, why, ft):
    $ flight_tries[w] = flight_tries.get(w, 1) + 1
    $ flater = [t for t in FLIGHT_SLOTS if t > ft]
    if flight_tries[w] > 2 or not flater:
        $ flight_out.add(w)
        $ phone_text = flight_phone_text(w, FLIGHT_GONE[w])
        phone "[phone_text]"
        return
    $ phone_text = flight_phone_text(w, FLIGHT_RETRY[w].get(why, FLIGHT_RETRY[w]["double"]))
    phone "[phone_text]"
    $ fbest = flight_retry_best(w, ft)
    menu:
        th "One more try. When?"
        "00:30" (good=(fbest == 30)) if 30 in flater:
            $ flight_plan[w] = 30
        "00:50" (good=(fbest == 50)) if 50 in flater:
            $ flight_plan[w] = 50
        "01:15" (good=(fbest == 75)) if 75 in flater:
            $ flight_plan[w] = 75
        "01:30" (good=(fbest == 90)) if 90 in flater:
            $ flight_plan[w] = 90
        "Leave it" (good=(fbest is None)):
            $ flight_plan[w] = None
            $ flight_out.add(w)
            $ phone_text = flight_phone_text(w, FLIGHT_LEFT[w])
            phone "[phone_text]"
    return


## Done for the flight.
label flight_asleep_kiki:
    $ flags.add("flight_kiki_asleep")
    sd "[ftime]. He turns to the aisle seat. Kiki is asleep. Completely. Head on the armrest, Señor Bubbles under her cheek, glitter on everything, snoring the smallest snore in aviation."
    th "She said before one. She said it with an emoji. I had one job."
    sd "He tucks the blanket over her shoulder and sits back down."
    return

label flight_smell_morgan:
    sd "[ftime]. Morgan is waiting outside the rear lavatory with her arms folded. He gets close enough to say hello. She sniffs, once."
    if "kiki" in flight_done:
        mo "Glitter."
    else:
        mo "Champagne. And somebody's very expensive perfume."
    mo "I said not straight from somebody else. I said I'd smell it. I said I wouldn't bother."
    sd "She walks back up the aisle to 23A, steps over his seat, and opens her book."
    mo "{dir}(not looking up){/dir} Happy New Year."
    return

label flight_smell_kiki:
    sd "[ftime]. Kiki is bouncing on her toes outside the rear lavatory. He gets close. She takes one breath, and her whole face crumples."
    ki "you smell like SIMONE. like, specifically. like the dark one."
    ki "I'm not crying. The cabin's just really dry. Go away. No, go away nicely."
    return


## 01:15: the wifi comes on, and Klara has been waiting. Tell her, or don't.
label flight_klara(late=False):
    $ clock = 25 * 60 + 15
    if late:
        sd "Somewhere in the middle of all that, the phone in his back pocket buzzes against the lavatory door. The wifi he paid nine euros for has come on."
        $ clock = 25 * 60 + 31
        sd "He reads it at 01:31, back in the aisle, with his shirt buttoned wrong."
    else:
        sd "Quarter past one. The cabin lights come down. Over the Bay of Biscay, the phone gets one bar of wifi he paid nine euros for."
    phone "{b}Klara ❤{/b}\nHAPPY NEW YEAR 🎆🎆 I'm at arrivals early with a sign. Hurry up. I still have the question 💛"
    if late:
        phone "{b}Klara ❤{/b}\nRead 01:31?? 🙃 busy up there?"
        $ suspect(1)
    menu:
        th "An hour from now she'll be hugging me."
        "Tell her everything, now, before you land":
            $ flags.add("confessed")
            sd "He types for twenty minutes. Every dentist, every gym, every airport. He doesn't delete any of it."
            phone "{b}You{/b}\n...I'm telling you now because you deserve to hear it before you hug me. I'm sorry. I'm so sorry, Klara."
            sd "Delivered. Read. No reply."
        "Say nothing":
            th "She doesn't need to know. That's what I tell myself. I'm very good at telling myself things."
    return


label flight_landing(cands):
    $ clock = 25 * 60 + 45
    sd "01:45. The seatbelt sign comes back on with its little ding. Below, through the dark, a long curve of orange lights: Lisbon."
    if "flight_kiki_asleep" in flags:
        sd "The wheels touch down, and Kiki sits bolt upright with the print of Señor Bubbles' face on her cheek."
        ki "Did we— did I— is this LISBON? I slept? I slept through the Mile High Club?"
        ki "Don't tell chat."
    if len(cands) == 3 and len(flight_done) == 3:
        call mile_crown
    elif flight_done:
        $ unlock_ending("mile_high")
    else:
        th "They texted. I had a plan. I'm landing in 23B with a plastic cup and a packet of pretzels."
    return


label mile_crown:
    sd "Over the coast, Rui stops at 23B with the last of the cava, takes a little enamel pin from his apron pocket, and puts it on the tray table without a word: a tiny pair of gold wings, and the letters MHC."
    fa "Three times in one flight, sir. To the minute. That's a company record. We're all very tired."
    sd "From 23A, Morgan turns a page without looking up, and the corner of her mouth moves. From 23C, a muffled scream into an axolotl."
    $ unlock_ending("mile_triple")
    return
