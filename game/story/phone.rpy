## The women's texts. Once you've met one of them she has your number, and she tells you where she's gone, when
## something can happen, and, after the kiss, where and when to find her (a rendezvous at her hiding spot).
## Miss it and she gives you one more chance. Everything arrives on the map, like Klara's messages.

define WOMAN_PHONE_NAMES = {"morgan": "Morgan 🖤", "kiki": "Kiki 💗", "simone": "Simone"}

## Where she's gone. One line per place she can be.
define MOVE_TEXTS = {
    "morgan": {
        "library": _("Back in the library. Chapter twenty. Come only if you can be quiet."),
        "terrace": _("Terrace. Weather report: bad. Come anyway."),
        "food_court": _("Eating chips alone in the food court like a widow in a French film."),
        "duty_free": _("Duty Free. Buying my sister something in colour. I need a witness."),
        "gate_b12": _("At the gate. Boarding soon. Not that I'm counting."),
        },
    "kiki": {
        "food_court": _("food court again!! snack break 🍜 come eat my fries"),
        "duty_free": _("duty free!!! testing every lip gloss for stream 💄 rate them for me"),
        "cafe": _("back at the café 📸 ring light is UP"),
        "gate_b12": _("at the gate charging my phone. it's on 3%. pray for me 🙏"),
        "bar": _("help the stag party recognised me and they're very nice and very drunk. bar 🍻"),
        },
    "simone": {
        "bar": _("Back at the bar. Deano had my martini ready. Efficient man."),
        "lounge": _("In the Aurora Lounge. You can't come in. Yet."),
        "duty_free": _("Duty Free. I need someone to carry things."),
        "gate_b12": _("At the gate. Composed. Mostly."),
        },
    }

## She's at the place where the kiss can happen.
define INVITE_TEXTS = {
    "morgan": _("Terrace. Clove cigarettes and judging aeroplanes. This is the weather report. Come."),
    "kiki": _("going LIVE at the café in 5!!! mysterious stranger cameo slot is open 👀"),
    "simone": _("Duty Free. Now. You're carrying things, and I have a question about perfume."),
    }

## After the kiss: the time and the place.
define RDV_TEXTS = {
    "morgan": _("Gate C30, %s. Under the security tape, past the dead escalator. Bring nothing."),
    "kiki": _("the Pop Con booth, %s 👀 padlock's open. knock on the curtain"),
    "simone": _("Aurora Lounge, %s. Bring the magnum. Don't drop it."),
    }
define RDV_HERE_TEXTS = {
    "morgan": _("I'm at C30. The snow's good. I'll wait until %s."),
    "kiki": _("I'm behind the curtain!!! it's so dark in here 🙈 until %s, then I turn into a pumpkin"),
    "simone": _("By the fire in the lounge. Paulo's given me the key. Until %s."),
    }
define RDV_MISSED_TEXTS = {
    "morgan": _("You didn't come. Fine. C30 again at %s. Last time."),
    "kiki": _("you didn't come 🥲 ok. one more try: %s. don't make me sad on camera"),
    "simone": _("You stood me up. Nobody stands me up. %s. Final offer."),
    }
define RDV_OVER_TEXTS = {
    "morgan": _("Never mind. Some windows close."),
    "kiki": _("it's ok. it's fine. 🥲 see you on the plane I guess"),
    "simone": _("Your loss. I've had better offers from the gate agent."),
    }
define NOT_YET_TEXTS = {
    "morgan": _("That was nice. I'm not sure about the rest yet. Ask me again later."),
    "kiki": _("that kiss!!! 😳 I need a minute to think about the rest ok?? come find me"),
    "simone": _("You kiss well. The rest is under review."),
    }

init python:

    def text_her(w, txt):
        store.inbox[w].append((clock_text(), txt))

    def rdv_slot(w, earliest):
        """A time she can wait for you at her hiding spot, or None if it's too late tonight."""
        start = max(earliest, SCENES[w][2][1])
        start = ((start + 4) // 5) * 5
        if start + 30 > FINAL_CALL:
            return None
        return (start, min(start + RDV_WAIT, FINAL_CALL))


## After the first meeting: she has your number.
label got_number(w):
    $ wn = WOMAN_NAMES[w]
    th "Before she goes, [wn] takes my phone out of my hand, types her number in, and hands it back without asking. Of course she does."
    $ text_her(w, _("This is me. Don't save me as anything stupid."))
    return

## After the kiss: a time and a place, if she likes you enough. If not yet, she says so, and asks later.
label set_rdv(w):
    if "guard_report" in flags:
        $ rdv_tries[w] = 2
        $ flags.add(w + "_locked")
        $ text_her(w, GUARD_SHUT_TEXTS[w])
        return
    if points[w] < SEX_NEED[w]:
        $ text_her(w, NOT_YET_TEXTS[w])
        return
    $ slot = rdv_slot(w, clock + 20)
    if slot is None:
        $ text_her(w, RDV_OVER_TEXTS[w])
        return
    $ rdv[w] = slot
    $ rdv_tries[w] += 1
    $ text_her(w, (RDV_TEXTS[w] % hhmm(slot[0])) + "\n" + GUARD_HINT_TEXTS[w])
    $ wn = WOMAN_NAMES[w]
    $ t0 = hhmm(slot[0])
    th "[wn], at [t0]. I put it in my calendar like a dentist's appointment. Then I take it out of my calendar."
    return


## On the map: where they've gone, rendezvous starting, rendezvous missed.
label women_phone:
    $ new = []
    python:
        for w in WOMEN:
            if store.stage[w] < 1 or closed(w):
                continue
            ## A rendezvous that passed without her.
            r = store.rdv.get(w)
            if r and store.clock > r[1] and store.stage[w] == 2:
                del store.rdv[w]
                store.flags.add(w + "_stood_up")
                if store.rdv_tries[w] < 2:
                    slot = rdv_slot(w, store.clock + 25)
                    if slot:
                        store.rdv[w] = slot
                        store.rdv_tries[w] += 1
                        text_her(w, RDV_MISSED_TEXTS[w] % hhmm(slot[0]))
                        new.append(w)
                        continue
                store.rdv_tries[w] = 2
                store.flags.add(w + "_rdv_over")
                text_her(w, RDV_OVER_TEXTS[w])
                new.append(w)
                continue
            ## Liked you more since the kiss: now she sets a time.
            if store.stage[w] == 2 and not store.rdv.get(w) and store.rdv_tries[w] == 0 and store.points[w] >= SEX_NEED[w] and "guard_report" not in store.flags:
                slot = rdv_slot(w, store.clock + 20)
                store.rdv_tries[w] = 1
                if slot:
                    store.rdv[w] = slot
                    text_her(w, (RDV_TEXTS[w] % hhmm(slot[0])) + "\n" + GUARD_HINT_TEXTS[w])
                else:
                    store.rdv_tries[w] = 2
                    text_her(w, RDV_OVER_TEXTS[w])
                new.append(w)
                continue
            ## She's moved.
            loc, ready = where(w)
            if store.last_loc.get(w) == loc:
                continue
            store.last_loc[w] = loc
            if loc == store.here:
                continue
            if in_rdv(w):
                text_her(w, RDV_HERE_TEXTS[w] % hhmm(store.rdv[w][1]))
            elif store.stage[w] == 1 and ready:
                text_her(w, INVITE_TEXTS[w])
            elif loc in MOVE_TEXTS[w]:
                text_her(w, MOVE_TEXTS[w][loc])
            else:
                continue
            new.append(w)
    $ i = 0
    while i < len(new):
        $ w = new[i]
        $ phone_time, phone_body = inbox[w][-1]
        $ phone_head = WOMAN_PHONE_NAMES[w]
        play sound "audio/sfx/buzz.ogg"
        phone "{b}[phone_head]{/b}\n[phone_body]"
        $ i += 1
    $ phone_time = None
    return


## Every text from them, newest first. From the gate menu, and from the phone panel on the map.
screen phone_inbox_map():
    use phone_inbox(Hide("phone_inbox_map"))

screen phone_inbox(close=Return()):
    modal True
    zorder 80
    add Solid("#000000b0")
    frame:
        background Frame("gui/frame.png", 24, 24)
        xalign 0.5 yalign 0.5 xsize 980 ysize 820 padding (40, 30)
        vbox:
            spacing 14
            text _("Messages") size 40 color "#f2c46d" bold True
            viewport:
                scrollbars "vertical" mousewheel True ysize 620
                vbox:
                    spacing 18
                    for w in WOMEN:
                        if inbox[w]:
                            vbox:
                                spacing 4
                                $ loc_name = PLACES[where(w)[0]][0] if not closed(w) else _("not answering")
                                text WOMAN_NAMES[w] + "  ·  " + loc_name size 28 bold True color WOMAN_COLORS[w]
                                for t, body in reversed(inbox[w][-4:]):
                                    text t + "   " + body size 22 color "#d8dcf0" substitute False
            textbutton _("Close") action close xalign 0.5
