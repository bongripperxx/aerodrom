## Money and the shops. Nothing at this airport is lying around for free: everything you give anyone tonight,
## you bought, at Duty Free, the florist in the winter garden, or the newsstand. You start with a little cash;
## the airline, Gaz, Mira and Ivo, Kiki's stream and Simone pay you more as the night goes on.
## Each woman likes different things (TASTES): a gift is worth 1-3 ♥ (one she doesn't like, ♡ −1), one gift
## each time you get closer to her, and her favourite opens a short extra scene (story/gifts.rpy).
## Klara gets what you bring her at arrivals.

define START_MONEY = 48     # plus the airline's €12 meal voucher at the gate (story/intro.rpy)
default money = START_MONEY
default bag = []            # what you bought and haven't given away
default bought = set()      # one of each, tonight
default gifts = {}          # "<her>_<stage>" -> what you gave her then (Ema: "ema_x")
default gift_skip = set()   # you said "not now", at this stage
default earned = []         # (time, amount, why), for the curious

## key: (name, price, icon, where you buy it, what it is, "the ..." in "Give her the ...")
define ITEMS = {
    "black_rose": (_("Black rose"), 12, "🥀", "florist", _("Dyed, the florist admits. She's very dramatic about it."), _("the black rose")),
    "sunflowers": (_("Sunflowers"), 18, "🌻", "florist", _("Bright enough to see from the plane. Like the dress on your lock screen."), _("the sunflowers")),
    "peonies": (_("Pink peonies"), 26, "🌸", "florist", _("Fat, soft and expensive. The florist calls them \"the good ones\"."), _("the peonies")),
    "red_rose": (_("One red rose"), 7, "🌹", "florist", _("In a plastic tube. Romance, airport edition."), _("the red rose")),
    "cactus": (_("Tiny cactus"), 9, "🌵", "florist", _("In a pot the size of an espresso cup. Needs nothing. Forgives everything."), _("the tiny cactus")),
    "perfume": (_("Sugar Bloom perfume"), 45, "🧴", "duty_free", _("Candyfloss and pear. Smells like a pop song."), _("the perfume")),
    "champagne": (_("Half-bottle of champagne"), 38, "🍾", "duty_free", _("Maison Dubois Brut, cold, with a little gold foil collar."), _("the champagne")),
    "chocolate": (_("Enormous chocolate bar"), 12, "🍫", "duty_free", _("Triangular. Longer than your forearm."), _("the chocolate")),
    "whisky": (_("Smoky whisky miniature"), 16, "🥃", "duty_free", _("Islay. Tastes like a bonfire on a beach."), _("the whisky")),
    "lipstick": (_("Cherry-red lipstick"), 29, "💄", "duty_free", _("The colour is called Riot. The box says so twice."), _("the lipstick")),
    "scarf": (_("Silk scarf, sea blue"), 95, "🧣", "duty_free", _("Blue like the sea in the photos Klara sends. Costs more than the flight."), _("the silk scarf")),
    "axolotl": (_("Tiny axolotl keychain"), 8, "🧸", "newsstand", _("Pink, plush, permanently surprised."), _("the axolotl keychain")),
    "sour": (_("Sour gummy worms"), 4, "🍬", "newsstand", _("Neon, sugared, legally a snack."), _("the gummy worms")),
    "slippers": (_("Airport slippers"), 15, "🥿", "newsstand", _("Grey, fluffy, folded into a pouch. Nobody has ever looked cool in them."), _("the slippers")),
    "book": (_("Gothic paperback"), 11, "📕", "newsstand", _("Carmilla. A vampire novella older than the airport, the city and your grandmother."), _("the paperback")),
    "powerbank": (_("Power bank"), 24, "🔋", "newsstand", _("Fully charged. For a streamer, or for a liar whose phone is \"dying\"."), _("the power bank")),
    }

define SHOPS = {
    "florist": (_("Petals & Gates"), _("A flower kiosk among the palms of the winter garden. The florist is doing a crossword and resents interruptions. Closes at ten."),
        ["black_rose", "sunflowers", "peonies", "red_rose", "cactus"]),
    "duty_free": (_("Duty Free"), _("A canyon of whisky, a skyline of perfume, chocolate the size of your forearm."),
        ["perfume", "champagne", "chocolate", "whisky", "lipstick", "scarf"]),
    "newsstand": (_("Read & Go"), _("The newsstand by security: magazines, sweets, chargers, and a rack of things nobody needs at 9 p.m. on New Year's Eve."),
        ["axolotl", "sour", "slippers", "book", "powerbank"]),
    }

## The two kiosks are on the map; Duty Free is a place of its own. Kiosks have no background of their own:
## the concourse does.
define KIOSKS = {"florist": _("flowers · till 22:00"), "newsstand": _("sweets · books")}
define FLORIST_CLOSES = 22 * 60

## 3 = her favourite (an extra scene), 2 = she likes it, 1 = it's nice, -1 = it's not her (♡ −1).
## Anything not listed is a 1.
define TASTES = {
    "morgan": {"black_rose": 3, "book": 2, "whisky": 2, "cactus": 2, "sour": 2,
               "sunflowers": -1, "red_rose": -1, "perfume": -1, "lipstick": -1},
    "kiki": {"axolotl": 3, "sour": 2, "powerbank": 2, "sunflowers": 2, "peonies": 2, "perfume": 2, "chocolate": 2,
             "lipstick": 2, "cactus": 2, "whisky": -1},
    "simone": {"slippers": 3, "whisky": 2, "peonies": 2, "scarf": 2,
               "champagne": -1, "red_rose": -1, "perfume": -1},
    "ema": {"peonies": 3, "champagne": 2, "scarf": 2, "red_rose": 2, "whisky": 2,
            "powerbank": -1, "perfume": -1},
    }

init python:

    def earn(n, why=None):
        store.money += n
        store.earned.append((clock_text(), n, why or ""))
        renpy.notify((_("Wallet +€%d") % n) + (("  ·  " + why) if why else ""))

    def pay(n):
        store.money = max(0, store.money - n)

    def can_buy(k):
        return k not in store.bought and store.money >= ITEMS[k][1]

    def buy(k):
        if not can_buy(k):
            return
        pay(ITEMS[k][1])
        store.bought.add(k)
        store.bag.append(k)
        renpy.restart_interaction()

    def item_name(k):
        return ITEMS[k][0]

    def bag_text():
        if not store.bag:
            return _("Nothing yet.")
        return "   ".join(ITEMS[k][2] + " " + ITEMS[k][0] for k in store.bag)

    def taste(w, k):
        return TASTES.get(w, {}).get(k, 1)

    def gift_key(w):
        return "ema_x" if w == "ema" else "%s_%d" % (w, store.stage[w])

    def test_shop(key):
        """Automated tests: a random route buys one or two things it can afford."""
        if store.test_route != "random":
            for k in store.test_buy:
                if ITEMS[k][3] == key and can_buy(k):
                    buy(k)
            return
        for _i in range(renpy.random.randint(0, 2)):
            ok = [k for k in SHOPS[key][2] if can_buy(k)]
            if ok:
                buy(renpy.random.choice(ok))

default test_buy = []


## A shop: what it sells, what it costs, your wallet, your bag.
screen shop(key):
    modal True
    zorder 50
    $ title, blurb, keys = SHOPS[key]
    add Solid("#05060cb8")
    frame:
        background Frame("gui/frame.png", 24, 24)
        align (0.5, 0.42) xsize 1260 padding (56, 38, 56, 36)
        vbox:
            spacing 12
            hbox:
                xfill True
                text title size 50 bold True color "#ffe2a8"
                text (_("Wallet  €%d") % money) size 34 color "#f2c46d" bold True xalign 1.0 yalign 0.5
            text blurb size 23 color "#b9bfd9" italic True
            null height 8
            for k in keys:
                $ name, price, icon, _where, desc, _gift = ITEMS[k]
                hbox:
                    spacing 22
                    text icon size 46 yalign 0.5 min_width 64
                    vbox:
                        xsize 800 yalign 0.5
                        text name size 28 bold True color "#ffffff"
                        text desc size 20 color "#b9bfd9"
                    text ("€%d" % price) size 30 bold True color "#f2c46d" yalign 0.5 min_width 92
                    if k in bought:
                        text _("Bought") size 24 color "#8fd3a8" yalign 0.5
                    else:
                        textbutton _("Buy"):
                            yalign 0.5
                            action Function(buy, k)
                            sensitive can_buy(k)
                            text_size 28
            null height 8
            hbox:
                spacing 14
                text _("In your bag:") size 22 color "#8f96b8" yalign 0.5
                text bag_text() size 22 color "#d8dcf0" xmaximum 900 yalign 0.5
            textbutton _("Done") action Return() xalign 1.0 text_size 30
    key "game_menu" action Return()


label shop(key):
    if in_test():
        $ test_shop(key)
    else:
        call screen shop(key)
    $ spend(5)
    return

## The kiosks: walk up, browse, walk on.
label kiosk(key):
    if key == "florist" and "florist_a" not in flags:
        $ flags.add("florist_a")
        sd "In the winter garden, between the palms and a fountain that has been switched off for the night, a kiosk under a striped awning: buckets of flowers, a till, a woman in her sixties doing a crossword in pen."
        minor "We close at ten. I'm telling you now so you don't cry about it at five past."
    elif key == "newsstand" and "newsstand_a" not in flags:
        $ flags.add("newsstand_a")
        sd "Read & Go, by the security exit: a wall of magazines, a wall of sweets, and a teenager behind the till who has given up on the year."
        minor "Everything's full price. It's New Year's Eve. Nobody's happy."
    call shop(key)
    return
