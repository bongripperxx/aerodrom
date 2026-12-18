## Layover: the clock, the three women, Klara, the evidence and the endings.
##
## Time is counted in minutes since midnight on 31 December. The flight was due out at 17:40; at 17:40 it is
## delayed to 23:40. Boarding starts at 23:00 and the gate closes at 23:20 (FINAL_CALL).
##
## stage[w]     how far it went with her: 0 not met, 1 met (flirt), 2 heat (kiss, hands), 3 sex
## points[w]    the flirt meter. No answer is simply right or wrong: every one adds 0-3 (point(w, n)) by how
##              well it suits her, and a few that really don't suit her take one off (cool(w)). She only lets
##              you kiss her at KISS_NEED and sleep with her at SEX_NEED (Ema: EMA_NEED, at nine).
##              Each one wants something different:
##                Morgan  honest, curious, quiet; no fast flirting, no flattery, never lie to her
##                Kiki    playful, a dork with her, sincere; never talk down to her or treat her as content
##                Simone  bold, direct, witty; no hesitating, no asking permission to have an opinion
##                Ema     flirt with her openly; she's 41 and done with shy men
## mistakes[w]  two close her route (closed(w))
## suspicion    how much Klara suspects: 4 or more and she knows by the time you land
## evidence     what is on you right now: "lipstick" (Morgan), "glitter" (Kiki), "perfume" (Simone).
##              The restroom washes it off; a video call or a hug at arrivals finds it.

define START_TIME = 17 * 60 + 40
define BOARDING = 23 * 60
define FINAL_CALL = 23 * 60 + 20
define DEPARTURE = 23 * 60 + 40
define TRAVEL = 5
define CHAT_COST = 10
define SEX_POINTS = 8   # the plane: she'll join you in the lavatory with this many fewer than SEX_NEED
## The flirt meter. Every answer adds 0 to 3, by how much it suits her; a good meeting gets you most of the
## way to a kiss, a good kiss most of the way to her hiding spot. Chats top it up.
define KISS_NEED = {"morgan": 24, "kiki": 26, "simone": 23}
define SEX_NEED = {"morgan": 48, "kiki": 72, "simone": 50}
define EMA_NEED = 33   # Ema at nine in the Skyline Lounge, if it didn't happen at six
define CAUGHT_AT = 4

define WOMEN = ("morgan", "kiki", "simone")
define WOMAN_NAMES = {"morgan": "Morgan", "kiki": "Kiki", "simone": "Simone", "ema": "Ema"}
## Before you know her name, the map says who you saw.
define WOMAN_HINTS = {"morgan": "someone in black", "kiki": "someone in pastel", "simone": "someone in a camel coat"}
define EVIDENCE_TEXT = {
    "lipstick": _("black lipstick on your collar"),
    "glitter": _("pink glitter on your jacket"),
    "perfume": _("her perfume, all over you"),
    "red_lipstick": _("red lipstick on your neck"),
    }
define WOMAN_COLORS = {"morgan": "#b48cff", "kiki": "#ff8fd0", "simone": "#f0a868", "ema": "#e07a8f", "klara": "#6fd3c7"}

## Where each woman is, all evening: (from, place). She stays at a place until her next entry. Nobody waits for
## you: they move every half hour or so, and once you've met them they text you where they've gone.
define SCHEDULES = {
    "morgan": [
        (START_TIME, "library"), (18 * 60 + 30, "food_court"), (19 * 60, "terrace"),
        (19 * 60 + 50, "food_court"), (20 * 60 + 20, "terrace"), (21 * 60 + 10, "duty_free"),
        (21 * 60 + 40, "terrace"), (22 * 60 + 15, "library"), (22 * 60 + 40, "gate_b12"),
        ],
    "kiki": [
        (START_TIME, "food_court"), (18 * 60 + 30, "duty_free"), (19 * 60, "cafe"),
        (20 * 60, "food_court"), (20 * 60 + 30, "cafe"), (21 * 60 + 20, "bar"),
        (21 * 60 + 50, "cafe"), (22 * 60 + 20, "gate_b12"),
        ],
    "simone": [
        (START_TIME, "bar"), (18 * 60 + 45, "duty_free"), (19 * 60 + 30, "lounge"),
        (20 * 60, "duty_free"), (20 * 60 + 50, "bar"), (21 * 60 + 20, "duty_free"),
        (21 * 60 + 50, "lounge"), (22 * 60 + 35, "gate_b12"),
        ],
    }

## Each woman's three scenes. The meeting happens wherever you find her (not in the lounge, which you can't get
## into yet). The kiss needs her at her place, from a given time. Sex is at her hiding spot, at the time she
## texts you (a rendezvous). (place or None, earliest time, label, minutes it takes)
define SCENES = {
    "morgan": [(None, START_TIME, "morgan_1", 15), ("terrace", 19 * 60, "morgan_2", 25), ("gate_c30", 20 * 60 + 30, "morgan_3", 30)],
    "kiki": [(None, START_TIME, "kiki_1", 15), ("cafe", 19 * 60, "kiki_2", 25), ("popcon", 20 * 60 + 30, "kiki_3", 30)],
    "simone": [(None, START_TIME, "simone_1", 15), ("duty_free", 19 * 60, "simone_2", 25), ("lounge", 20 * 60 + 30, "simone_3", 30)],
    }
define HIDEOUTS = {"morgan": "gate_c30", "kiki": "popcon", "simone": "lounge"}
define RDV_WAIT = 70

## Places on the map: name, where the card sits on the floor plan (centre), background.
define PLACES = {
    "gate_b12":   (_("Gate B12"), (250, 270), "bg_gate_b12"),
    "terrace":    (_("Smokers' terrace"), (482, 297), "bg_terrace"),
    "library":    (_("Library"), (365, 640), "bg_library"),
    "cafe":       (_("Café Bean There"), (598, 476), "bg_cafe"),
    "duty_free":  (_("Duty Free"), (720, 680), "bg_duty_free"),
    "food_court": (_("Food court"), (845, 476), "bg_food_court"),
    "bar":        (_("Runway Bar"), (1095, 528), "bg_bar"),
    "restroom":   (_("Restrooms"), (1095, 624), "bg_restroom"),
    "lounge":     (_("Aurora Lounge"), (1000, 245), "bg_lounge"),
    "skyline":    (_("Skyline Lounge (closed)"), (1192, 332), "bg_skyline"),
    "popcon":     (_("Pop Con booth"), (1012, 780), "bg_popcon"),
    "gate_c30":   (_("Gate C30"), (1160, 890), "bg_gate_c30"),
    ## The two shop kiosks (systems/shops.rpy), in the atrium either side of the winter garden.
    "florist":    (_("Florist"), (566, 578), "bg_concourse"),
    "newsstand":  (_("Newsstand"), (872, 592), "bg_concourse"),
    }

## Secret endings show as "· · · (secret)" in the Endings list until reached.
define SECRET_ENDINGS = {"secret_klara"}
define ENDINGS = [
    ("mile_triple", _("Mile High Club ★ Triple Crown"), _("All three, at 35,000 feet, one after another.")),
    ("mile_high", _("Mile High Club"), _("Midnight in the lavatory of AW 318.")),
    ("stay_morgan", _("Midnight at Gate C30"), _("You let the plane go without you. Morgan stayed.")),
    ("stay_kiki", _("Behind the Curtain"), _("You let the plane go without you. Kiki went live at midnight.")),
    ("stay_simone", _("After Hours"), _("You let the plane go without you. Simone opened the champagne.")),
    ("caught", _("Caught at Arrivals"), _("Klara already knew.")),
    ("got_away", _("Got Away With It"), _("Klara never found out. Your phone buzzed in the taxi.")),
    ("clean_break", _("Clean Break"), _("You told Klara the truth before you landed.")),
    ("secret_klara", _("Secret ending: Home for New Year"), _("Nobody at the airport. Klara, in Lisbon, at last.")),
    ("stranded", _("Stranded"), _("You missed the plane. Alone.")),
    ]

default player_name = "Luka"
default clock = START_TIME
default here = "gate_b12"
default stage = {w: 0 for w in WOMEN}
default points = {w: 0 for w in WOMEN + ("ema",)}   # Ema has a meter too (EMA_NEED)
default mistakes = {w: 0 for w in WOMEN}
default chatted = set()
default suspicion = 0
default evidence = set()
default klara_done = set()
default flags = set()
default boarding_called = False
default staying_with = None
## After the kiss she names a time at her hiding spot: rdv[w] = (from, to). rdv_tries[w]: how many she's set.
default rdv = {}
default rdv_tries = {w: 0 for w in WOMEN}
default met_at = {}
## Her texts: inbox[w] = list of (time, text), newest last. last_loc[w]: where she last told you she was.
default inbox = {w: [] for w in WOMEN}
default last_loc = {}
default endings_this_run = []
default phone_time = None
## Automated tests only (game/tests/): a list of places to walk to instead of the map, or "random";
## test_pick = "first" answers every menu with its first choice.
default test_route = None
default test_pick = None

default persistent.show_directions = True
default persistent.show_points = True
default persistent.endings = set()

init python:

    def hhmm(m):
        m = int(m) % (24 * 60)
        return "%02d:%02d" % (m // 60, m % 60)

    def clock_text():
        return hhmm(store.clock)

    def time_left_text():
        left = BOARDING - store.clock
        if left <= 0:
            left = FINAL_CALL - store.clock
            if left <= 0:
                return _("Gate closed")
            return _("FINAL CALL · gate closes in %d min") % left
        h, m = divmod(left, 60)
        if h:
            return _("Boarding in %dh %02dm") % (h, m)
        return _("Boarding in %d min") % m

    def spend(minutes):
        store.clock += minutes

    def point(w, n=1):
        """The flirt meter: 0 to 3 for an answer, by how much she liked it."""
        store.points[w] = max(0, store.points[w] + n)
        if persistent.show_points and n > 0:
            renpy.notify("%s  %s" % (WOMAN_NAMES[w], "♥" * n))

    def cool(w, n=1):
        """She liked that less. Not a mistake: closeness goes down a little."""
        store.points[w] = max(0, store.points[w] - n)
        if persistent.show_points:
            renpy.notify(_("%s  ♡ −%d") % (WOMAN_NAMES[w], n))

    def closeness_text(w):
        p = store.points[w]
        if closed(w):
            return _("done with you")
        if store.stage[w] >= 3:
            return _("yours, tonight")
        if p >= SEX_NEED[w]:
            return _("wants you")
        if p >= KISS_NEED[w]:
            return _("would kiss you")
        if p >= KISS_NEED[w] // 2:
            return _("warming up")
        return _("not sure about you")

    def mistake(w):
        if "test_no_mistakes" in store.flags:
            return
        store.mistakes[w] += 1
        if persistent.show_points:
            if closed(w):
                renpy.notify(_("%s is done with you") % WOMAN_NAMES[w])
            else:
                renpy.notify(_("%s didn't like that") % WOMAN_NAMES[w])

    def closed(w):
        return store.mistakes[w] >= 2

    def set_stage(w, n):
        if n > store.stage[w]:
            store.stage[w] = n

    def suspect(n=1):
        store.suspicion = max(0, store.suspicion + n)
        if persistent.show_points:
            if n > 0:
                renpy.notify(_("Klara: suspicion +%d") % n)
            elif n < 0:
                renpy.notify(_("Klara relaxes a little"))

    def klara_mood():
        s = store.suspicion
        if s <= 0:
            return _("misses you")
        if s == 1:
            return _("a little off")
        if s == 2:
            return _("quiet. too quiet")
        if s == 3:
            return _("asking questions")
        return _("knows something")

    def mark(what):
        """Something of hers is on you: lipstick, glitter or perfume."""
        store.evidence.add(what)

    def scheduled_place(w, t=None):
        t = store.clock if t is None else t
        loc = SCHEDULES[w][0][1]
        for start, place in SCHEDULES[w]:
            if start <= t:
                loc = place
        return loc

    def in_rdv(w, t=None):
        t = store.clock if t is None else t
        r = store.rdv.get(w)
        return bool(r) and r[0] <= t <= r[1] and store.stage[w] == 2   # arriving at the last minute still counts

    def where(w):
        """Where she is right now, and whether her next scene can happen there."""
        s = store.stage[w]
        if closed(w):
            return "gate_b12", False
        if in_rdv(w):
            return HIDEOUTS[w], True
        loc = scheduled_place(w)
        if s >= 3:
            return loc, False
        place, earliest, label, cost = SCENES[w][s]
        if store.clock < earliest:
            return loc, False
        if s == 0:
            return loc, loc != "lounge"
        if s == 1:
            return loc, loc == place and store.clock >= store.met_at.get(w, 0) + 20 and store.points[w] >= KISS_NEED[w]
        return loc, False

    def women_at(loc):
        return [w for w in WOMEN if where(w)[0] == loc]

    def next_scene(w):
        s = store.stage[w]
        if s >= 3:
            return None
        return SCENES[w][s]

    def known(w):
        return store.stage[w] >= 1

    def place_locked(loc):
        if loc == "florist" and store.clock >= FLORIST_CLOSES:
            return _("Closed at ten")
        if loc == "lounge" and store.stage["simone"] < 2:
            return _("Members and guests only")
        if loc == "skyline" and "ema_met" not in store.flags:
            return _("Closed for renovation")
        if loc == "popcon" and store.stage["kiki"] < 2:
            return _("Closed for the night")
        if loc == "gate_c30" and store.stage["morgan"] < 2:
            return _("Closed for the night")
        return None

    def unlock_ending(key):
        if key not in store.endings_this_run:
            store.endings_this_run.append(key)
        persistent.endings.add(key)

    def ending_info(key):
        for k, title, desc in ENDINGS:
            if k == key:
                return title, desc
        return key, ""

    def in_test():
        return store.test_route is not None or store.test_pick is not None

    def test_choice_index(items):
        """Automated tests: which menu answer to pick. "first", "last", or a list of words to avoid."""
        if store.test_pick == "first":
            for i, it in enumerate(items):
                if it.kwargs.get("good"):
                    return i
            return 0
        if store.test_pick == "last":
            return len(items) - 1
        ok = [i for i, it in enumerate(items) if not any(a in it.caption for a in store.test_pick)]
        for i in ok:
            if items[i].kwargs.get("good"):
                return i
        return ok[0] if ok else 0

    def test_next_place():
        if store.test_route == "smart":
            ## Wherever one of them is ready for her next scene (her hiding spot when she's waiting there),
            ## otherwise the gate, which passes the time.
            if store.clock >= BOARDING:
                return "gate_b12"
            ## The one whose chance ends soonest: her rendezvous, or her next move.
            def deadline(w):
                if in_rdv(w):
                    return store.rdv[w][1]
                return min([t for t, _p in SCHEDULES[w] if t > store.clock] or [FINAL_CALL])
            now = store.clock
            best = None
            for w in WOMEN:
                loc = where(w)[0]
                store.clock = now + (0 if loc == store.here else TRAVEL)   # she has to still be there when you arrive
                ok = where(w) == (loc, True) and not place_locked(loc)
                if ok and (best is None or deadline(w) < best[0]):
                    best = (deadline(w), loc)
                store.clock = now
            return best[1] if best else "gate_b12"
        if store.test_route == "random":
            options = [k for k in PLACES if not place_locked(k)]
            if store.clock >= BOARDING and renpy.random.random() < 0.5:
                return "gate_b12"
            return renpy.random.choice(options)
        if store.test_route:
            return store.test_route.pop(0)
        return "gate_b12"

    def had_sex(w):
        """Her last scene, or the plane."""
        return store.stage[w] >= 3

    def sex_count():
        """Everyone you slept with before landing, Ema included."""
        return sum(1 for w in WOMEN if had_sex(w)) + (1 if "ema_sex" in store.flags else 0)
