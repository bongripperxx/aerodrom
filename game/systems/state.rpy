## Layover: the clock, the three women, Klara, the evidence and the endings.
##
## Time is counted in minutes since midnight on 31 December. The flight was due out at 17:40; at 17:40 it is
## delayed to 23:40. Boarding starts at 23:00 and the gate closes at 23:20 (FINAL_CALL).
##
## stage[w]     how far it went with her: 0 not met, 1 met (flirt), 2 heat (kiss, hands), 3 sex
## points[w]    affection (+1 for a good answer); sex needs SEX_POINTS of them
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
define SEX_POINTS = 2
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

## Each woman's three scenes: where it happens, the window when it can happen (from, to), its label and how
## long it takes. Before the window opens she is still where her last scene was; after it closes she has
## given up on the evening and sits at gate B12 with everyone else.
define ROUTES = {
    "morgan": [
        ("library", START_TIME, 20 * 60 + 30, "morgan_1", 15),
        ("terrace", 19 * 60, 22 * 60, "morgan_2", 25),
        ("gate_c30", 20 * 60 + 30, FINAL_CALL, "morgan_3", 30),
        ],
    "kiki": [
        ("food_court", START_TIME, 20 * 60, "kiki_1", 15),
        ("cafe", 19 * 60, 21 * 60 + 30, "kiki_2", 25),
        ("popcon", 20 * 60 + 30, FINAL_CALL, "kiki_3", 30),
        ],
    "simone": [
        ("bar", START_TIME, 20 * 60, "simone_1", 15),
        ("duty_free", 19 * 60, 21 * 60 + 30, "simone_2", 25),
        ("lounge", 20 * 60 + 30, FINAL_CALL, "simone_3", 30),
        ],
    }

## Places on the map: name, where the card sits on the floor plan (centre), background.
define PLACES = {
    "gate_b12":   (_("Gate B12"), (425, 245), "bg_gate_b12"),
    "terrace":    (_("Smokers' terrace"), (425, 395), "bg_terrace"),
    "library":    (_("Library"), (290, 555), "bg_library"),
    "cafe":       (_("Café Bean There"), (555, 555), "bg_cafe"),
    "duty_free":  (_("Duty Free"), (820, 555), "bg_duty_free"),
    "food_court": (_("Food court"), (1085, 555), "bg_food_court"),
    "bar":        (_("Runway Bar"), (1350, 555), "bg_bar"),
    "restroom":   (_("Restrooms"), (1640, 555), "bg_restroom"),
    "lounge":     (_("Aurora Lounge"), (1450, 285), "bg_lounge"),
    "skyline":    (_("Skyline Lounge (closed)"), (1450, 420), "bg_skyline"),
    "popcon":     (_("Pop Con booth"), (1475, 735), "bg_popcon"),
    "gate_c30":   (_("Gate C30"), (1475, 885), "bg_gate_c30"),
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
default points = {w: 0 for w in WOMEN}
default mistakes = {w: 0 for w in WOMEN}
default chatted = set()
default suspicion = 0
default evidence = set()
default klara_done = set()
default flags = set()
default boarding_called = False
default staying_with = None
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
        store.points[w] += n
        if persistent.show_points:
            renpy.notify("%s  ♥ +%d" % (WOMAN_NAMES[w], n))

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

    def where(w):
        """Where she is on the map right now, and whether her next scene can play there."""
        s = store.stage[w]
        if closed(w) or s >= 3:
            return "gate_b12", False
        loc, start, end, label, cost = ROUTES[w][s]
        if store.clock < start:
            return ROUTES[w][s - 1][0] if s > 0 else loc, False
        if store.clock <= end:
            return loc, True
        return "gate_b12", False

    def women_at(loc):
        return [w for w in WOMEN if where(w)[0] == loc]

    def next_scene(w):
        s = store.stage[w]
        if s >= 3:
            return None
        return ROUTES[w][s]

    def known(w):
        return store.stage[w] >= 1

    def place_locked(loc):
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

    def test_choice_index(items):
        """Automated tests: which menu answer to pick. "first", "last", or a list of words to avoid."""
        if store.test_pick == "first":
            return 0
        if store.test_pick == "last":
            return len(items) - 1
        for i, it in enumerate(items):
            if not any(a in it.caption for a in store.test_pick):
                return i
        return 0

    def test_next_place():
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
