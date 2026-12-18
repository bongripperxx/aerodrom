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


## The flight phone: a chat with each of them (answer with a time), and Rui's timetable under Plan. Your plan so
## far sits beside the phone.
screen flight_phone(cands):
    modal True
    zorder 90
    use phone_backdrop
    $ tab = flight_tab if (flight_tab in cands or flight_tab == "plan") else cands[0]
    if tab == "plan":
        $ ftitle, fwho, fsub = _("AW 318 · tonight"), None, _("What Rui said, saved in Notes")
    else:
        $ ftitle, fwho, fsub = PHONE_NAMES[tab], tab, _("on board · seat 23B")
    use phone_device(ftitle, fwho, fsub, "✈"):
        vbox:
            xsize PHONE_CONTENT_W spacing 12
            hbox:
                spacing 6
                for w in cands:
                    $ on = (w == tab)
                    button:
                        alt (WOMAN_NAMES[w] + " chat")
                        padding (12, 6, 12, 8)
                        background Frame(Transform("gui/handset/tab.png", matrixcolor=TintMatrix(PHONE_COLORS[w])) if on else "gui/handset/tab.png", 20, 20)
                        hover_background Frame("gui/handset/chip_hover.png", 20, 20)
                        action SetVariable("flight_tab", w)
                        hbox:
                            spacing 4
                            text WOMAN_NAMES[w] size 17 bold True color ("#ffffff" if on else PHONE_COLORS[w])
                            if w not in flight_plan:
                                text "•" size 17 color ("#ffffff" if on else "#e0524a")
                $ on = (tab == "plan")
                button:
                    alt _("Plan tab")
                    padding (12, 6, 12, 8)
                    background Frame(Transform("gui/handset/tab.png", matrixcolor=TintMatrix(PHONE_GOLD)) if on else "gui/handset/tab.png", 20, 20)
                    hover_background Frame("gui/handset/chip_hover.png", 20, 20)
                    action SetVariable("flight_tab", "plan")
                    text _("Plan") size 17 bold True color (PHONE_INK if on else PHONE_GOLD)
            if tab == "plan":
                vbox:
                    spacing 8
                    for t, what in FLIGHT_INFO:
                        hbox:
                            spacing 12
                            text t size 17 color "#7b809c" min_width 124
                            text what size 17 color PHONE_INK xmaximum 300
            else:
                use phone_thread_view(flight_chat.get(tab, []), 500, 12)
                text _("Answer with a time:") size 15 color "#7b809c"
                hbox:
                    spacing 6
                    for t in FLIGHT_SLOTS:
                        $ picked = (flight_plan.get(tab, "none") == t)
                        button:
                            alt (flight_time(t) + " reply")
                            padding (12, 8, 12, 9)
                            background Frame(Transform("gui/handset/chip.png", matrixcolor=TintMatrix(PHONE_COLORS[tab])) if picked else "gui/handset/chip.png", 20, 20)
                            hover_background Frame("gui/handset/chip_hover.png", 20, 20)
                            action Function(flight_answer, tab, t)
                            text flight_time(t) size 18 bold True color ("#ffffff" if picked else PHONE_INK)
                $ picked = (tab in flight_plan and flight_plan[tab] is None)
                button:
                    alt _("Not tonight reply")
                    padding (14, 8, 14, 9)
                    background Frame(Transform("gui/handset/chip.png", matrixcolor=TintMatrix("#7b809c")) if picked else "gui/handset/chip.png", 20, 20)
                    hover_background Frame("gui/handset/chip_hover.png", 20, 20)
                    action Function(flight_answer, tab, None)
                    text _("Not tonight") size 18 color ("#ffffff" if picked else PHONE_INK)
    ## Beside the phone: the plan so far, and putting the phone away.
    frame:
        xpos PHONE_SIDE_X yalign 0.5 xsize 820
        background Frame("gui/frame.png", 24, 24)
        padding (44, 34, 44, 34)
        vbox:
            spacing 10
            text _("YOUR PLAN") size 24 bold True color "#f2c46d"
            for t in FLIGHT_SLOTS:
                $ who = [w for w in cands if flight_plan.get(w) == t]
                hbox:
                    spacing 16
                    text flight_time(t) size 24 color "#9aa0b8" min_width 90
                    if who:
                        text " + ".join(WOMAN_NAMES[w] for w in who) size 24 bold True color WOMAN_COLORS[who[0]]
                    else:
                        text "·" size 24 color "#5b6078"
            $ nope = [WOMAN_NAMES[w] for w in cands if w in flight_plan and flight_plan[w] is None]
            if nope:
                text (_("Not tonight: ") + ", ".join(nope)) size 20 color "#9aa0b8" italic True
            null height 12
            if flight_ready(cands):
                text _("You can still change your mind. Once the phone's away, the plan is the plan.") size 20 color "#9aa0b8"
            else:
                text _("Answer each of them.") size 20 color "#9aa0b8"
            textbutton _("Put the phone away"):
                sensitive flight_ready(cands)
                action Return(True)
                text_size 28 text_bold True text_color "#f2c46d" text_hover_color "#ffe2a8" text_insensitive_color "#5b6078"
