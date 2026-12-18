## Captions, title cards, the phone box, event-picture cards, profile cards, the airport map and its clock,
## the endings list and the end card.

init python:

    def _dir_tag(tag, argument, contents):
        """{dir}(…){/dir}: an acting note inside a line, hidden when stage directions are off."""
        if not persistent.show_directions:
            return []
        return ([(renpy.TEXT_TAG, "i"), (renpy.TEXT_TAG, "color=#9aa3c7"), (renpy.TEXT_TAG, "size=-5")]
                + contents + [(renpy.TEXT_TAG, "/size"), (renpy.TEXT_TAG, "/color"), (renpy.TEXT_TAG, "/i")])

    config.custom_text_tags["dir"] = _dir_tag

    def place_caption(text):
        renpy.show_screen("place_caption", text=text)

    PROFILES = {
        "morgan": ("Morgan Vale", 27, _("Mortuary make-up artist"),
            _("Flying to Lisbon for her sister's engagement party, which she is dreading."),
            _("Black lipstick, silver rings, platform boots, a long black coat, and a book whose cover she won't show you.")),
        "kiki": ("Kiki Moreira", 25, _("Streamer, 410k followers"),
            _("Flying to Lisbon to host the New Year's panel at Pop Con. Has a mortgage and an accountant, and will tell you so."),
            _("Lilac hair in two buns, a pastel cardigan over a crop top, platform trainers, heart-shaped sunglasses, a phone covered in charms.")),
        "klara": ("Klara Marić", 28, _("Architect, your girlfriend of four years"),
            _("Moved to Lisbon fourteen months ago for the job of her life. Has champagne in the fridge and a question for you at midnight."),
            _("Dark hair, a sunflower dress, laughing at whoever's holding the camera. Your lock screen.")),
        "ema": ("Ema Novak", 41, _("Interior architect, divorced"),
            _("Flying to Lisbon to spend New Year's with a man she's about to dump. Designed the airport's new Skyline Lounge, which opens in March. She still has the key card."),
            _("Auburn waves, a cream trench coat, reading glasses on a chain, laugh lines she refuses to hide, and a way of looking at you that makes you feel twenty.")),
        "simone": ("Simone Laurent", 29, _("Brand director, champagne house"),
            _("Flying to Lisbon to run a New Year's launch party that starts without her if this plane doesn't."),
            _("Honey-brown curls, freckles, gold hoops, a camel coat, heels she walks faster in than you do in trainers.")),
        }


## A place's name, top left, for a few seconds after you arrive.
## Between two places (label transit): where from, where to, and the clock when you get there.
screen transit_card(a, b):
    zorder 50
    frame:
        background Frame("gui/caption.png", 30, 12)
        xalign 0.5 yalign 0.8 padding (48, 16, 48, 18)
        vbox:
            spacing 4
            text (a + "   →   " + b) size 36 color "#ffffff" bold True xalign 0.5 substitute False
            text (_("%d min  ·  %s") % (TRAVEL, hhmm(clock + TRAVEL))) size 24 color "#f2c46d" xalign 0.5

screen place_caption(text):
    zorder 40
    timer 4.0 action Hide("place_caption", transition=dissolve)
    frame:
        background Frame("gui/caption.png", 30, 12)
        xpos 40 ypos 36 padding (38, 14, 28, 14)
        hbox:
            spacing 18
            text text size 30 color "#fff1d6"
            text clock_text() size 30 color "#f2c46d" bold True
        at transform:
            alpha 0.0 xoffset -20
            easein 0.6 alpha 1.0 xoffset 0


## Big centred card: the title, a chapter, an ending.
screen title_card_scr(big, small):
    zorder 60
    add Solid("#0b0d1ce8")
    vbox:
        align (0.5, 0.45) spacing 18
        text big xalign 0.5 size 96 color "#ffffff" bold True text_align 0.5
        if small:
            text small xalign 0.5 size 36 color "#ffe2a8" text_align 0.5

label title_card(big, small=""):
    show screen title_card_scr(big, small)
    with dissolve
    pause 2.2
    hide screen title_card_scr
    with dissolve
    return


## The phone box: notifications and messages.
screen phone_say(who, what):
    zorder 30
    frame:
        background Frame("gui/phone_card.png", 36, 36)
        xalign 0.5 ypos 70 xsize 900 padding (44, 30, 44, 34)
        vbox:
            spacing 10
            if phone_time:
                text _("PHONE  ·  [phone_time]") size 22 color "#c8902e" bold True
            else:
                text "PHONE  ·  " + clock_text() size 22 color "#c8902e" bold True
            text what id "what"


## An event picture that isn't drawn yet: a dark card with a gold edge, and what the picture shows.
screen cg_say(who, what):
    zorder 30
    add Solid("#05060ccc")
    frame:
        background Frame("gui/frame.png", 24, 24)
        align (0.5, 0.42) xsize 1320 padding (70, 46, 70, 54)
        vbox:
            spacing 18
            text _("EVENT PICTURE") size 22 color "#f2c46d" bold True xalign 0.5
            text what id "what"


## The first time you learn who she is: her card, with her age on it.
screen profile_card(w):
    zorder 70
    modal True
    $ full, age, job, why, look = PROFILES[w]
    add Solid("#05060cb0")
    frame:
        background Frame("gui/frame.png", 24, 24)
        align (0.5, 0.45) xsize 1100 padding (64, 46, 64, 46)
        vbox:
            spacing 16
            hbox:
                spacing 24
                text full size 58 bold True color WOMAN_COLORS[w]
                text _("%d") % age size 58 color "#ffffff" yalign 1.0
            text job size 30 color "#ffe2a8"
            text why size 28 color "#e6e8f5"
            text look size 26 color "#b9bfd9" italic True
            null height 10
            textbutton _("Continue") action Return() xalign 1.0 text_size 28
    key "dismiss" action Return()

label show_profile(w):
    call screen profile_card(w) with dissolve
    return


## The clock, on the map and in every scene: top right, small.
screen clock_hud():
    zorder 20
    if not _menu and not renpy.get_screen("airport_map"):
        frame:
            background Frame("gui/caption.png", 30, 12)
            xalign 1.0 xoffset -36 ypos 30 padding (30, 10, 24, 10)
            hbox:
                spacing 14
                text clock_text() size 30 color "#f2c46d" bold True
                text time_left_text() size 22 color "#d8dcf0" yalign 0.5


## The airport map. Click a place to go there; moving costs TRAVEL minutes.
screen airport_map():
    modal True
    add "images/map/map_base.png"

    ## Time, bottom left.
    frame:
        background Frame("gui/frame.png", 24, 24)
        xpos 36 ypos 700 padding (34, 20, 40, 22)
        vbox:
            spacing 2
            text clock_text() size 70 color "#f2c46d" bold True
            if clock >= BOARDING:
                text time_left_text() size 26 color "#ff7a7a" bold True
            else:
                text time_left_text() size 26 color "#d8dcf0"
            text _("AW 318 to Lisbon · departs 23:40") size 20 color "#8f96b8"
            text guard_round_text() size 20 color "#cfd3e6"
            null height 6
            hbox:
                spacing 12
                text (_("Wallet €%d") % money) size 26 color "#8fd3a8" bold True
                if bag:
                    text "  ".join(ITEMS[k][2] for k in bag) size 24 yalign 0.5

    ## The right-hand column: Klara, then the last text from each woman who has your number.
    vbox:
        xpos 1374 ypos 28 spacing 16
        frame:
            background Frame("gui/frame.png", 24, 24)
            padding (34, 20, 34, 22) xsize 520
            vbox:
                spacing 6
                hbox:
                    spacing 14
                    text _("Klara") size 30 color "#6fd3c7" bold True
                    text klara_mood() size 24 color "#d8dcf0" yalign 0.5
                if evidence:
                    text _("On you:") size 20 color "#ff9a7a"
                    for e in sorted(evidence):
                        text "· " + EVIDENCE_TEXT[e] size 20 color "#ffc2a8"
                else:
                    text _("Nothing on you. For now.") size 20 color "#8f96b8"
                if ledger:
                    textbutton (_("What you've told her (%d) ›") % len(ledger)):
                        action Show("ledger_notes")
                        padding (0, 4, 0, 0)
                        text_size 20 text_color "#6fd3c7" text_hover_color "#ffe2a8"
        if any(known(w) for w in WOMEN):
            frame:
                background Frame("gui/frame.png", 24, 24)
                padding (34, 14, 34, 16) xsize 520
                vbox:
                    spacing 4
                    for w in WOMEN:
                        if known(w):
                            $ full = min(points[w], SEX_NEED[w]) * 6 // SEX_NEED[w]
                            hbox:
                                spacing 12
                                text WOMAN_NAMES[w] size 22 color WOMAN_COLORS[w] bold True min_width 110
                                text "♥" * full + "♡" * (6 - full) size 22 color WOMAN_COLORS[w] min_width 150
                                text closeness_text(w) size 20 color "#b9bfd9" yalign 0.5
        if any(inbox[w] for w in WOMEN):
            button:
                xsize 520
                padding (34, 16, 34, 18)
                background Frame("gui/frame.png", 24, 24)
                hover_background Frame(Transform("gui/frame.png", matrixcolor=BrightnessMatrix(0.18)), 24, 24)
                action Show("phone_inbox_map")
                vbox:
                    spacing 8
                    text _("PHONE  ·  click to read everything") size 18 color "#c8902e" bold True
                    for w in WOMEN:
                        if inbox[w]:
                            $ t, body = inbox[w][-1]
                            vbox:
                                text t + "  " + WOMAN_NAMES[w] size 18 color WOMAN_COLORS[w] bold True substitute False
                                text body size 18 color "#d8dcf0" substitute False

    for key in PLACES:
        use map_card(key)

    frame:
        background Frame("gui/caption.png", 30, 12)
        xcenter 690 yalign 1.0 yoffset -64 padding (30, 10)
        if clock >= BOARDING:
            text _("Boarding at B12. Go to the gate to board, or stay out a little longer.") size 22 color "#ffb0a0"
        else:
            text _("Pick a place. Going there takes [TRAVEL] min. ♥ means something can happen there now. 🔦 is security.") size 22 color "#d8dcf0"

screen map_card(key):
    $ name, pos, bgname = PLACES[key]
    $ lock = place_locked(key)
    $ ws = women_at(key)
    $ is_here = (key == here)
    $ boarding_glow = (key == "gate_b12" and clock >= BOARDING)
    $ kiosk = key in KIOSKS
    button:
        xcenter pos[0] ycenter pos[1] xsize (196 if kiosk else 232)
        padding (16, 8, 16, 10)
        background Frame(Transform("gui/frame.png", alpha=(0.55 if lock else 0.95)), 20, 20)
        hover_background Frame(Transform("gui/frame.png", matrixcolor=BrightnessMatrix(0.18)), 20, 20)
        action (NullAction() if lock else Return(key))
        vbox:
            spacing 2
            text name size 23 bold True color ("#7b809c" if lock else ("#ff9a7a" if boarding_glow else "#ffffff"))
            if lock:
                text "· " + lock size 17 color "#7b809c"
            elif is_here:
                text _("You are here") size 17 color "#f2c46d"
            elif boarding_glow:
                text _("BOARDING") size 17 color "#ff9a7a" bold True
            elif kiosk:
                text KIOSKS[key] size 16 color "#c8b98f"
            if guard_place() == key and clock < BOARDING:
                text _("🔦 Security") size 17 color "#cfd3e6"
            for w in ws:
                $ ready = where(w)[1]
                $ label_text = (WOMAN_NAMES[w] if known(w) else WOMAN_HINTS[w]) + ("  ♥" if ready else "")
                text label_text size 19 color WOMAN_COLORS[w]


## Endings: from the main menu. An ending you haven't reached shows as · · ·
screen endings_menu():
    tag menu
    use game_menu(_("Endings"), scroll="viewport"):
        vbox:
            spacing 22
            $ got = len([k for k, t, d in ENDINGS if k in persistent.endings])
            text "%d of %d endings" % (got, len(ENDINGS)) size 30 color "#f2c46d"
            for k, title, desc in ENDINGS:
                if k in persistent.endings:
                    vbox:
                        text title size 32 color "#ffffff" bold True
                        text desc size 24 color "#b9bfd9"
                elif k in SECRET_ENDINGS:
                    text _("· · ·  (secret)") size 32 color "#5d637f"
                else:
                    text "· · ·" size 32 color "#5d637f"


## The last card: which endings this run reached.
screen end_card():
    zorder 60
    add Solid("#0b0d1c")
    vbox:
        align (0.5, 0.45) spacing 22
        text "LAYOVER" xalign 0.5 size 110 color "#ffffff" bold True
        for k in endings_this_run:
            $ t, d = ending_info(k)
            text t xalign 0.5 size 46 color "#f2c46d" italic True
        null height 40
        text _("The end. Happy New Year.") xalign 0.5 size 32 color "#b9bfd9"
