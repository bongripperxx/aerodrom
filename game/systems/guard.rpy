## Security's round. One guard walks the terminal all evening, twenty minutes a stop, and you can see where he is
## on the map (🔦). If he's at a hiding spot while you're in there with her, his torch finds the curtain and you get
## a few seconds to choose: hide (each spot has one place that works, and she texts you which), talk your way out
## (only works if he's never seen you before), or hold out a €10 note. Caught three times and he reports you:
## every hiding spot you haven't been to yet is locked for the rest of the night. No new backgrounds: it plays in the hiding spot's own.

define 1 GUARD_ROUND = [
    (START_TIME, "gate_b12"), (18 * 60, "skyline"), (18 * 60 + 20, "bar"), (18 * 60 + 40, "food_court"),
    (19 * 60, "popcon"), (19 * 60 + 20, "lounge"), (19 * 60 + 40, "gate_c30"), (20 * 60, "duty_free"),
    (20 * 60 + 20, "restroom"), (20 * 60 + 40, "popcon"), (21 * 60, "gate_c30"), (21 * 60 + 20, "skyline"),
    (21 * 60 + 40, "lounge"), (22 * 60, "popcon"), (22 * 60 + 20, "gate_c30"), (22 * 60 + 40, "lounge"),
    (23 * 60, "gate_b12"),
    ]
define GUARD_BRIBE = 10

## Each hiding spot: where it is, the torch, the quiet when he's elsewhere, the one place that works, and two that don't.
define HIDING = {
    "morgan": {
        "place": "gate_c30",
        "torch": _("Far down the pier, a door bangs. Footsteps on the moving walkway that isn't moving. A torch beam, swinging, coming closer."),
        "quiet": _("Far down the pier, at the other end of the airport, a radio crackles and fades. Nobody comes. The snow keeps them company."),
        "good": (_("The jet bridge door"), _("The jet bridge door sighs shut behind them. Through its little window: the torch sweeping the empty seats, the dead escalator, the snow. Morgan's breath on his neck, slow and perfectly calm.")),
        "bad": [
            (_("Behind the dead escalator"), _("The escalator hides exactly half a person. He is not half a person.")),
            (_("Flat on the floor between the seats"), _("The torch works along the rows, patient as a lawnmower, and finds them on row four.")),
            ],
        },
    "kiki": {
        "place": "popcon",
        "torch": _("Footsteps. Heavy ones, outside the booth. A torch beam slides over the cardboard robots and stops on the curtain."),
        "quiet": _("Out on the concourse a floor polisher hums past and away. Nobody comes. Security is somewhere else, bless him."),
        "good": (_("Behind Mecha-Steve, the giant cardboard robot"), _("Mecha-Steve is two metres of cardboard and dignity. The torch slides over his face and moves on. Kiki shakes with silent laughter against his back.")),
        "bad": [
            (_("Under the counter"), _("The counter is open at the back. The torch knows this. The torch has seen everything.")),
            (_("Freeze among the mannequins"), _("He makes a very good mannequin for about four seconds. Then Kiki sneezes.")),
            ],
        },
    "simone": {
        "place": "lounge",
        "torch": _("Footsteps in the service corridor. A torch under the door. Simone puts her hand over his mouth and doesn't even look round."),
        "quiet": _("Somewhere in the terminal a radio crackles, far away. Nobody comes to the Aurora Lounge. Paulo's key is a good key."),
        "good": (_("The cold room at the back"), _("The cold room is three degrees and smells of oysters. Simone stands in it in nothing but his jacket, unbothered, like she's waiting for a table. The torch passes the door and keeps going.")),
        "bad": [
            (_("Behind the stacked crates"), _("Champagne crates are very good at hiding champagne. Not people.")),
            (_("Behind the curtain by the fire"), _("The curtain stops at the knee. Four bare feet in the firelight. Very artistic.")),
            ],
        },
    "ema": {
        "place": "skyline",
        "torch": _("Footsteps, beyond the hoarding. A torch beam slides along the plastic sheeting, slow, and stops."),
        "quiet": _("A torch beam swings across the concourse, far off, going the other way. Nobody comes. She doesn't even look."),
        "good": (_("Behind the bar, under the plastic"), _("Under the bar, under the plastic, Ema's hand flat on his chest, not one breath out of place. The torch makes a slow lap of the lounge and leaves.")),
        "bad": [
            (_("The coat cupboard"), _("The coat cupboard has been locked since the renovation started. The torch arrives while he's still pulling the handle.")),
            (_("Behind the piano"), _("There is no piano. There used to be a piano. The plastic sheeting has a piano-shaped hole in it, and that is exactly where the torch looks.")),
            ],
        },
    }

## With the time and place of the rendezvous, she tells you where to hide.
define GUARD_HINT_TEXTS = {
    "morgan": _("If a torch comes: the jet bridge door. He never opens it. It alarms."),
    "kiki": _("ps if security comes hide behind Mecha-Steve (big cardboard robot). NOBODY ever looks at Mecha-Steve 🤖"),
    "simone": _("If anyone comes: the cold room at the back. Paulo says the guard won't go in. He's scared of it."),
    }
## After the report: every closed area is locked.
define GUARD_SHUT_TEXTS = {
    "morgan": _("Security's chained the doors at C30. Someone got reported. I can guess who. Find me on the plane."),
    "kiki": _("NOOO security put a new padlock on the booth 😭 who did this. (you did this.) see you on the plane??"),
    "simone": _("Paulo says security has locked the store. Apparently there's a man. Apparently it's you. The plane, then."),
    }

default guard_caught = 0
default guard_seen = 0

init python:

    def guard_place(t=None):
        """Where the guard's round is at time t."""
        t = store.clock if t is None else t
        loc = GUARD_ROUND[0][1]
        for start, place in GUARD_ROUND:
            if start <= t:
                loc = place
        return loc

    def guard_next(t=None):
        """(time, place) of his next stop, or None."""
        t = store.clock if t is None else t
        for start, place in GUARD_ROUND:
            if start > t:
                return start, place
        return None

    def guard_round_text():
        here_now = PLACES[guard_place()][0]
        nxt = guard_next()
        if nxt is None or store.clock >= BOARDING:
            return _("🔦 %s") % here_now
        return _("🔦 %s · next: %s, %s") % (here_now, PLACES[nxt[1]][0], hhmm(nxt[0]))

    def guard_comes(w):
        """Is his round at her hiding spot while you're in there (now, or a quarter of an hour in)?"""
        place = HIDING[w]["place"]
        return guard_place(store.clock) == place or guard_place(store.clock + 15) == place

    def guard_report(now):
        """Caught three times: every hiding spot is locked. Rendezvous that haven't happened are off (not the one
        you're in the middle of, with her)."""
        store.flags.add("guard_report")
        for w in WOMEN:
            if w != now and store.stage[w] == 2:
                store.rdv.pop(w, None)
                store.rdv_tries[w] = 2
                store.flags.add(w + "_locked")
                text_her(w, GUARD_SHUT_TEXTS[w])


## In the middle of a scene at a hiding spot.
label guard_round(w):
    $ hd = HIDING[w]
    if not guard_comes(w):
        $ hd_line = hd["quiet"]
        sd "[hd_line!t]"
        return
    $ hd_line = hd["torch"]
    sd "[hd_line!t]"
    $ hd_good, hd_good_line = hd["good"]
    $ hd_bad1, hd_bad1_line = hd["bad"][0]
    $ hd_bad2, hd_bad2_line = hd["bad"][1]
    menu:
        th "The torch. I've got about three seconds."
        "[hd_good!t]" (good=True):
            sd "[hd_good_line!t]"
            guard "{dir}(into the radio){/dir} Nothing. Just the snow. Carrying on."
            $ point(w, 1)
            $ flags.add("guard_dodged")
            return
        "[hd_bad1!t]":
            sd "[hd_bad1_line!t]"
        "[hd_bad2!t]":
            sd "[hd_bad2_line!t]"
        "Stay put and talk your way out":
            if guard_seen == 0:
                $ guard_seen += 1
                sd "The torch finds his face. He gives it his best airport smile."
                p "Evening. I'm completely lost. I was looking for the toilets and the toilets were very well hidden."
                guard "...In a closed area. With the lights off."
                guard "I'll believe you once, sir. Once. Happy New Year."
                sd "The beam moves on. The footsteps don't hurry."
                return
            sd "The torch finds his face. He opens his mouth to explain."
            guard "Don't. I've heard this one."
        "Hold out a €[GUARD_BRIBE] note" if money >= GUARD_BRIBE:
            $ pay(GUARD_BRIBE)
            $ guard_seen += 1
            sd "A hand comes into the torchlight, takes the note, and goes away again."
            guard "I didn't see anything. I'm buying my wife a scarf. Happy New Year, sir."
            return
    $ guard_caught += 1
    $ guard_seen += 1
    if guard_caught == 1:
        sd "The torch finds his shoes. It stays on them for a long second."
        guard "...Evening, sir."
        menu:
            "\"Evening.\"":
                guard "Lovely night for it."
            "\"Lovely night for it.\"":
                guard "That's my line, sir. Get your own line."
            "Say nothing and hope shoes can't be recognised":
                guard "I'll remember the shoes, sir."
        sd "He writes it all down in a little notebook, very slowly: the place, the time, the shoes. Fifteen minutes of his notebook. Then the beam moves on."
    elif guard_caught == 2:
        sd "The torch finds his face this time. The guard is the same guard. Of course he is."
        guard "You again."
        menu:
            "\"Me again.\"":
                pass
            "\"Would you believe I'm lost?\"":
                guard "In a room you need a key card for? I'd believe you're lost, sir. Not geographically."
            "\"Happy New Year?\"":
                guard "Don't. Don't you Happy New Year me."
        guard "That's two, sir. I've got four hours left on this shift. Don't make it three."
        sd "Another page of the notebook. Fifteen minutes. The beam moves on."
    else:
        sd "The torch comes round the corner, finds him, and stops. A long, deep sigh from behind it."
        guard "Three, sir."
        guard "{dir}(into the radio){/dir} Control, it's me. Yes. Him again. Lock the closed areas. All of them. I'm not doing this all night."
        guard "You've got five minutes, sir. Then I lock the lot."
        sd "He waits outside, whistling, very loudly."
        $ guard_report(w)
    $ spend(15)
    return
