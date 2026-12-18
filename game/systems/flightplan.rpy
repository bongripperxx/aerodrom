## The flight: the Mile High Club as a plan you make on the phone. The words are in story/flight.rpy.
##
## After midnight, each woman who's up for it texts you on her own: which lavatory, and what she won't do.
## You answer each one with a time (or "not tonight") on the flight phone, with Rui's timetable beside it.
## Then the flight plays out, slot by slot, the way you planned it:
##   - the drinks trolley is in the aisle 00:25-00:50: at 00:30 nobody gets anywhere;
##   - Simone has her business-class supper first: before 01:00 she says no (a queue at 00:10, supper after);
##   - Kiki falls asleep at 01:00;
##   - Morgan won't come straight from anybody else, and Kiki won't come straight from Simone (they'd smell it);
##   - two at the same time: you pick one there and then;
##   - Klara's wifi message comes at 01:15: in a lavatory just then, you read it late (suspicion +1).
## When the time goes wrong (trolley, queue, supper, two at once), she gives you one more try: she texts and you
## pick a later time. Asleep, or the wrong smell, and she's done for the flight.
## The plan that gets all three, with nothing going wrong: Morgan 00:10, Kiki 00:50, Simone 01:30.

define FLIGHT_SLOTS = [10, 30, 50, 75, 90]     # minutes after midnight: 00:10, 00:30, 00:50, 01:15, 01:30
define FLIGHT_TROLLEY = (25, 49)
define FLIGHT_SUPPER_END = 60
define FLIGHT_KIKI_SLEEPS = 60
define FLIGHT_WIFI = 75
define FLIGHT_HARD = ("asleep", "smell")

## Rui's announcement, as it stays pinned on the flight phone.
define FLIGHT_INFO = [
    ("00:10", _("Seatbelt sign off")),
    ("00:25–00:50", _("Drinks trolley in the aisle")),
    ("00:30", _("Supper in business class")),
    ("01:15", _("Wifi on, €9")),
    ("01:45", _("Seatbelt sign on for landing")),
    ]

default flight_plan = {}        # woman -> minute after midnight, or None for "not tonight"
default flight_chat = {}        # woman -> [("in" or "out", text)]
default flight_tab = None
default flight_tries = {}       # woman -> how many times she's been given a time (a second miss ends it)
default flight_done = []        # who you got to, in order
default flight_out = set()      # who's done for the flight
default flight_lav_at = None    # the slot you spent in a lavatory, if any (for Klara's wifi message)
default ftime = ""

init python:
    def flight_time(t):
        return "%02d:%02d" % (t // 60, t % 60)

    def flight_setup(cands):
        store.flight_plan = {}
        store.flight_tries = {}
        store.flight_done = []
        store.flight_out = set()
        store.flight_lav_at = None
        store.flight_tab = cands[0]
        store.flight_chat = {}
        for w in cands:
            first, rule, extra = FLIGHT_ASK[w]
            lines = [first, rule]
            if extra and ((w == "morgan" and len(cands) > 1) or (w == "kiki" and "simone" in cands)):
                lines.append(extra)
            store.flight_chat[w] = [("in", l) for l in lines]

    def flight_answer(w, t):
        before = store.flight_plan.get(w, "none")
        if before == t:
            return
        store.flight_plan[w] = t
        chat = store.flight_chat.setdefault(w, [])
        if t is None:
            chat.append(("out", _("Not tonight. Sorry.")))
            chat.append(("in", FLIGHT_ACK[w][2]))
        elif before == "none":
            chat.append(("out", _("%s. I'll be there.") % flight_time(t)))
            chat.append(("in", FLIGHT_ACK[w][0]))
        else:
            chat.append(("out", _("Actually, make it %s.") % flight_time(t)))
            chat.append(("in", FLIGHT_ACK[w][1]))
        renpy.restart_interaction()

    def flight_ready(cands):
        return all(w in store.flight_plan for w in cands)

    def flight_problem(w, t, done):
        """Why it won't work if you go to her at t, after the ones in done; None if it will."""
        if FLIGHT_TROLLEY[0] <= t <= FLIGHT_TROLLEY[1]:
            return "trolley"
        if w == "simone" and t < FLIGHT_SUPPER_END:
            return "queue" if t < 30 else "supper"
        if w == "kiki" and t >= FLIGHT_KIKI_SLEEPS:
            return "asleep"
        if w == "morgan" and done:
            return "smell"
        if w == "kiki" and "simone" in done:
            return "smell"
        return None

    def flight_simulate(plan, cands, done=(), start=0, first=None):
        """What a plan gets you without second tries, from slot index start: (who, mishaps, Klara read late)."""
        done = list(done)
        out = set(store.flight_out)
        mishaps = 0
        late = False
        for i, t in enumerate(FLIGHT_SLOTS[start:]):
            booked = [w for w in cands if plan.get(w) == t and w not in done and w not in out]
            if not booked:
                continue
            if i == 0 and first in booked:
                pick = first
            else:
                ok = [w for w in booked if flight_problem(w, t, done) is None]
                pick = ok[0] if ok else booked[0]
            mishaps += len(booked) - 1
            out.update(w for w in booked if w != pick)
            if flight_problem(pick, t, done) is None:
                done.append(pick)
                late = late or t == FLIGHT_WIFI
            else:
                mishaps += 1
                out.add(pick)
        return done, mishaps, late

    def flight_score(result):
        done, mishaps, late = result
        return (len(done), -mishaps, -int(late))

    def flight_best(cands):
        import itertools
        best = None
        for combo in itertools.product(FLIGHT_SLOTS + [None], repeat=len(cands)):
            plan = dict(zip(cands, combo))
            s = flight_score(flight_simulate(plan, cands))
            if best is None or s > best[0]:
                best = (s, plan)
        return best[1]

    def flight_cands():
        return [w for w in WOMEN if w in store.flight_plan]

    def flight_double_best(booked, t):
        """Two (or three) at once: the one to pick, so the rest of the plan does best."""
        i = FLIGHT_SLOTS.index(t)
        return max(booked, key=lambda w: flight_score(flight_simulate(store.flight_plan, flight_cands(), store.flight_done, i, w)))

    def flight_retry_best(w, t):
        """Her second try: the later time that does best, or None."""
        i = FLIGHT_SLOTS.index(t) + 1
        best = (None, None)
        for nt in [None] + [x for x in FLIGHT_SLOTS if x > t]:
            plan = dict(store.flight_plan)
            plan[w] = nt
            s = flight_score(flight_simulate(plan, flight_cands(), store.flight_done, i))
            if best[0] is None or s > best[0]:
                best = (s, nt)
        return best[1]

    def flight_test_plan(cands):
        """Automated tests: the best plan, or a random one on a random run."""
        if store.test_route == "random":
            return {w: renpy.random.choice(FLIGHT_SLOTS + [None]) for w in cands}
        return flight_best(cands)

    def flight_phone_text(w, body):
        return "{b}" + PHONE_NAMES[w] + "{/b}\n" + body


## The flight phone: Rui's timetable and your plan on the left, a chat with each of them on the right.
screen flight_phone(cands):
    modal True
    zorder 90
    add Solid("#05060cb8")
    $ tab = flight_tab if flight_tab in cands else cands[0]
    frame:
        ## Two layers of the phone card, so the cabin doesn't show through a screen this big.
        background Fixed(Frame("gui/phone_card.png", 36, 36), Frame("gui/phone_card.png", 36, 36))
        align (0.5, 0.5) xsize 1320 padding (44, 34, 44, 30)
        vbox:
            spacing 22
            hbox:
                spacing 44
                ## Left: what happens on this flight, and the plan so far.
                vbox:
                    xsize 420 spacing 10
                    text _("AW 318  ·  TONIGHT") size 22 bold True color "#c8902e"
                    text _("What Rui said, saved in Notes") size 16 color "#9aa0b8" italic True
                    for t, what in FLIGHT_INFO:
                        hbox:
                            spacing 12
                            text t size 19 color "#7b809c" min_width 124
                            text what size 19 color "#1b1d2a"
                    null height 14
                    text _("YOUR PLAN") size 22 bold True color "#c8902e"
                    for t in FLIGHT_SLOTS:
                        $ who = [w for w in cands if flight_plan.get(w) == t]
                        hbox:
                            spacing 12
                            text flight_time(t) size 19 color "#7b809c" min_width 74
                            if who:
                                text " + ".join(WOMAN_NAMES[w] for w in who) size 19 bold True color PHONE_COLORS[who[0]]
                            else:
                                text "·" size 19 color "#c0c4d4"
                    $ nope = [WOMAN_NAMES[w] for w in cands if w in flight_plan and flight_plan[w] is None]
                    if nope:
                        text (_("Not tonight: ") + ", ".join(nope)) size 17 color "#9aa0b8" italic True
                ## Right: her chat.
                vbox:
                    xsize 740 spacing 12
                    hbox:
                        spacing 10
                        for w in cands:
                            $ on = (w == tab)
                            button:
                                alt (WOMAN_NAMES[w] + " chat")
                                padding (16, 7, 16, 9)
                                background Solid(PHONE_COLORS[w] if on else "#e6e8f0")
                                hover_background Solid("#ffe2a8")
                                action SetVariable("flight_tab", w)
                                hbox:
                                    spacing 6
                                    text PHONE_NAMES[w] size 19 bold True color ("#ffffff" if on else PHONE_COLORS[w])
                                    if w not in flight_plan:
                                        text "•" size 19 color ("#ffffff" if on else "#e0524a")
                    viewport:
                        xsize 740 ysize 420
                        mousewheel True
                        yinitial 1.0
                        vbox:
                            spacing 8
                            for kind, body in flight_chat.get(tab, []):
                                if kind == "in":
                                    frame:
                                        background Solid("#eef0f6")
                                        padding (16, 9, 16, 10) xmaximum 600
                                        text body size 21 color "#1b1d2a" substitute False
                                else:
                                    frame:
                                        xalign 1.0
                                        background Solid("#2b2f4a")
                                        padding (16, 9, 16, 10) xmaximum 600
                                        text body size 21 color "#ffffff" substitute False
                    text _("Answer with a time:") size 17 color "#7b809c"
                    hbox:
                        spacing 10
                        for t in FLIGHT_SLOTS:
                            $ picked = (flight_plan.get(tab, "none") == t)
                            button:
                                alt (flight_time(t) + " reply")
                                padding (16, 8, 16, 9)
                                background Solid(PHONE_COLORS[tab] if picked else "#f4ead8")
                                hover_background Solid("#ffe2a8")
                                action Function(flight_answer, tab, t)
                                text flight_time(t) size 20 bold True color ("#ffffff" if picked else "#1b1d2a")
                        $ picked = (tab in flight_plan and flight_plan[tab] is None)
                        button:
                            alt _("Not tonight reply")
                            padding (16, 8, 16, 9)
                            background Solid("#7b809c" if picked else "#e6e8f0")
                            hover_background Solid("#ffe2a8")
                            action Function(flight_answer, tab, None)
                            text _("Not tonight") size 20 color ("#ffffff" if picked else "#1b1d2a")
            hbox:
                xfill True
                if flight_ready(cands):
                    text _("You can still change your mind. Once the phone's away, the plan is the plan.") size 17 color "#9aa0b8" yalign 0.5
                else:
                    text _("Answer each of them.") size 17 color "#9aa0b8" yalign 0.5
                textbutton _("Put the phone away"):
                    xalign 1.0
                    sensitive flight_ready(cands)
                    action Return(True)
                    text_size 22 text_bold True text_color "#c8902e" text_hover_color "#e0a040" text_insensitive_color "#c8c3b8"
