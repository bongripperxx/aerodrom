## The phone. One handset, always in the same place, with whatever is behind it out of focus: only what's on its
## screen changes. Everything you do on the phone happens on it:
##
##   texting in the story     phone "{b}Klara ❤{/b}\n..." opens it; the thread fills up message by message, your
##                            thoughts and the choices sit to its right. Anyone in the room speaking puts it away.
##   live texts               a notification drops in at the top right (with her timer); a click opens the phone
##                            with the chat and the replies (systems/livephone.rpy).
##   Messages, Notes          from the map and the gate.
##   the flight plan          on the plane (systems/flightplan.rpy).
##
## The handset is drawn here, in code, so its words are always sharp and can be translated. The only pictures it
## will need are the contact photos (images/phone/avatar_<who>.png, a circle is drawn until they exist).

define PHONE_X = 600              # centre of the handset on screen
define PHONE_W = 540
define PHONE_H = 1000
define PHONE_SCREEN_W = PHONE_W - 36
define PHONE_SCREEN_H = PHONE_H - 36
define PHONE_CONTENT_W = PHONE_SCREEN_W - 48
define PHONE_SIDE_X = 960         # thoughts, choices and buttons, right of the handset
define PHONE_INK = "#1b1d2a"
define PHONE_GREY = "#8a8fa6"
define PHONE_GOLD = "#c8902e"

default phone_story_open = False  # texting in the story: open until someone in the room speaks
default phone_thread = "klara"    # whose thread the story is in
default phone_names = {}          # what the phone calls someone it has no PHONE_NAMES entry for (Ema, Dentist)

init -2 python:
    import re as _phone_re

    PHONE_WHO = ("klara", "morgan", "kiki", "simone", "ema", "dentist")

    def phone_name(k):
        return PHONE_NAMES.get(k) or store.phone_names.get(k) or k.title()

    def phone_color(k):
        return PHONE_COLORS.get(k) or WOMAN_COLORS.get(k) or "#5b6078"

    def phone_clock():
        return store.phone_time or clock_text()

    def phone_battery():
        """It was charged at lunch. It isn't now."""
        return max(7, 71 - max(0, store.clock - START_TIME) // 6)

    def phone_network():
        if "boarded" in store.flags or store.here == "plane":
            return _("✈ AW 318")
        return _("T2 Wi-Fi")

    def phone_parse(text):
        """A story text, '{b}Klara ❤{/b}\\nbody', as [(who, name, kind, body)] for the thread."""
        m = _phone_re.match(r"\{b\}(.*?)\{/b\}\n?(.*)\Z", text, _phone_re.S)
        if not m:
            return [(store.phone_thread, phone_name(store.phone_thread), "in", text)]
        name, body = m.group(1), m.group(2)
        if name == "You":
            k = store.phone_thread
            return [(k, phone_name(k), "out", body)]
        low = name.lower()
        k = next((w for w in PHONE_WHO if w in low), low.split()[0] if low.split() else "klara")
        if "·" in name:
            ## "4 missed calls · Klara ❤", then "Klara ❤: ???"
            head = name.split("·")[0].strip()
            short = name.split("·")[-1].strip()
            if body.startswith(short + ":"):
                body = body[len(short) + 1:].strip()
            return [(k, short, "sys", head), (k, short, "in", body)]
        return [(k, name, "in", body)]

    def phone_story_add(text):
        for k, name, kind, body in phone_parse(text):
            if k not in PHONE_NAMES and kind != "out":
                store.phone_names[k] = name
            store.live_log.setdefault(k, []).append((kind, body))
            store.phone_thread = k
        store.phone_story_open = True
        renpy.show_screen("phone_story_back")
        renpy.show_screen("phone_story")

    def phone_close():
        if store.phone_story_open or renpy.get_screen("phone_story"):
            store.phone_story_open = False
            renpy.hide_screen("phone_story")
            renpy.hide_screen("phone_story_back")

    def phone_any_open():
        return bool(store.phone_story_open or renpy.get_screen("live_phone_open") or renpy.get_screen("phone_inbox")
                or renpy.get_screen("ledger_notes") or renpy.get_screen("flight_phone"))

    ## Anyone but the phone and your own thoughts speaking puts the phone away.
    def _phone_speaker_cb(event, interact=True, phone_keep=False, **kwargs):
        if event == "begin" and not phone_keep:
            phone_close()

    config.all_character_callbacks.append(_phone_speaker_cb)

    class PhoneSpeaker(object):
        """The `phone` character: puts the text on the handset's thread, then says it (invisibly: it's on the phone)."""

        def __init__(self, char):
            self.char = char

        def __call__(self, what, interact=True, **kwargs):
            phone_story_add(renpy.substitute(what))
            return self.char(what, interact=interact, **kwargs)

        def predict(self, what):
            return self.char.predict(what)

    def phone_backdrop_image():
        """Whatever is behind the phone, out of focus: the place you're in (or the map)."""
        if renpy.get_screen("airport_map"):
            return Transform("images/map/map_base.png", blur=26, zoom=1.05, align=(0.5, 0.5))
        t = shot_tag()
        if t is None:
            return Solid("#05060c")
        attrs = tuple(renpy.get_attributes(t) or ())
        return Transform(" ".join((t,) + attrs), blur=30, zoom=1.06, align=(0.5, 0.5))

    def phone_avatar(k):
        f = "images/phone/avatar_%s.png" % k
        if renpy.loadable(f):
            return Transform(f, xysize=(56, 56))
        return None


## The scene behind the phone, out of focus and a little darker.
screen phone_backdrop():
    add phone_backdrop_image()
    add Solid("#05060c70")


## The handset itself. Whatever is inside `use phone_device(...):` goes on its screen, under the status bar and
## the header.
screen phone_device(title=None, who=None, sub=None, icon="·"):
    fixed:
        xysize (PHONE_W, PHONE_H)
        xanchor 0.5 xpos PHONE_X yalign 0.5
        add Frame("gui/handset/body.png", 92, 92) pos (-20, -20) xysize (PHONE_W + 40, PHONE_H + 40)
        frame:
            pos (18, 18) xysize (PHONE_SCREEN_W, PHONE_SCREEN_H)
            background Frame("gui/handset/screen.png", 56, 56)
            padding (0, 0)
            fixed:
                ## Status bar.
                text phone_clock() size 20 bold True color PHONE_INK pos (38, 18)
                add Transform("gui/handset/island.png", xysize=(118, 28)) xalign 0.5 ypos 13
                hbox:
                    xalign 1.0 xoffset -34 ypos 20 spacing 8
                    text phone_network() size 14 color PHONE_INK yalign 0.5
                    $ pct = phone_battery()
                    fixed:
                        xysize (30, 15) yalign 0.5
                        add Solid(PHONE_INK) xysize (30, 15)
                        add Solid("#f6f3ec") pos (2, 2) xysize (26, 11)
                        add Solid("#e0524a" if pct < 20 else PHONE_INK) pos (3, 3) xysize (max(2, 24 * pct // 100), 9)
                    text ("%d%%" % pct) size 15 color PHONE_INK yalign 0.5
                ## Header: who this is.
                if title:
                    hbox:
                        pos (28, 64) spacing 14
                        $ av = phone_avatar(who) if who else None
                        fixed:
                            xysize (56, 56)
                            if av:
                                add av
                            else:
                                add Transform("gui/handset/avatar.png", xysize=(56, 56), matrixcolor=TintMatrix(phone_color(who) if who else PHONE_GOLD))
                                text (title[:1] if who else icon) size 26 bold True color "#ffffff" align (0.5, 0.5)
                        vbox:
                            yalign 0.5
                            text title size 26 bold True color (phone_color(who) if who else PHONE_INK)
                            if sub:
                                text sub size 15 color PHONE_GREY
                    add Solid("#e3ddd1") pos (0, 136) xysize (PHONE_SCREEN_W, 2)
                ## The app.
                frame:
                    background None padding (0, 0)
                    pos (24, 150 if title else 64)
                    xysize (PHONE_CONTENT_W, PHONE_SCREEN_H - (150 if title else 64) - 34)
                    transclude
                add "gui/handset/homebar.png" xalign 0.5 yalign 1.0 yoffset -12


## A thread: her texts on the left, yours on the right, notes ("Seen 21:40") small in the middle.
screen phone_thread_view(log, height, n=12):
    viewport:
        xsize PHONE_CONTENT_W ysize height
        yinitial 1.0 mousewheel True draggable True
        vbox:
            xsize PHONE_CONTENT_W spacing 10
            null height 4
            for kind, body in log[-n:]:
                if kind == "in":
                    frame:
                        background Frame("gui/handset/bubble_in.png", 22, 22)
                        padding (18, 11, 18, 13) xmaximum 384
                        text body size 22 color PHONE_INK substitute False
                elif kind == "out":
                    frame:
                        xalign 1.0
                        background Frame("gui/handset/bubble_out.png", 22, 22)
                        padding (18, 11, 18, 13) xmaximum 384
                        text body size 22 color "#ffffff" substitute False
                elif kind == "sys":
                    text body size 16 color "#e0524a" bold True xalign 0.5
                elif kind == "time":
                    text body size 14 color PHONE_GREY xalign 0.5
                else:
                    text body size 15 color PHONE_GREY italic True xalign 1.0
            null height 4


## Texting in the story. The phone line itself is on the handset, so the say screen for it shows nothing.
screen phone_story_back():
    zorder -5
    use phone_backdrop

screen phone_story():
    zorder 30
    $ k = phone_thread
    use phone_device(phone_name(k), k, _("mobile")):
        use phone_thread_view(live_log.get(k, []), PHONE_SCREEN_H - 150 - 34 - 76)
        add Frame("gui/handset/input.png", 26, 26) xysize (PHONE_CONTENT_W, 52) yalign 1.0 yoffset -10
        text _("Message") size 19 color "#b7b2a6" ypos 1.0 yanchor 1.0 yoffset -24 xpos 22

screen phone_say(who, what):
    zorder 31
    text what id "what" size 2 color "#00000000" xpos -50 ypos -50

## While the phone is out, your thoughts and the choices sit to its right.
style phone_side_frame is default:
    xpos PHONE_SIDE_X ypos 150 xsize 820
    background Frame("gui/frame.png", 24, 24)
    padding (44, 32, 44, 36)

style phone_side_text is say_dialogue:
    xpos 0 ypos 0 xsize 732
    size 32

style phone_choice_vbox is choice_vbox:
    xalign 0.0 xpos PHONE_SIDE_X ypos 690 yanchor 0.5

style phone_choice_button is choice_button:
    xsize 820

style phone_choice_button_text is choice_button_text


## Live texts: the notification, and the phone when you open it.
screen live_banner(c):
    $ said = [b for k, b in live_log.get(c["who"], []) if k == "in"]
    $ first = said[-1] if said else ""
    $ more = len(live_waiting())
    button:
        alt _("Open the phone")
        xalign 1.0 xoffset -24 ypos 118 xsize 520
        padding (26, 18, 26, 18)
        background Frame("gui/handset/banner.png", 34, 34)
        hover_background Frame("gui/handset/banner_hover.png", 34, 34)
        action [SetVariable("live_notes_open", False), Show("live_phone_open")]
        at transform:
            alpha 0.0 yoffset -30
            easein 0.25 alpha 1.0 yoffset 0
        vbox:
            spacing 6
            hbox:
                xfill True
                text ("MESSAGES  ·  " + clock_text()) size 15 bold True color PHONE_GOLD
                if more > 1:
                    text (_("%d new") % more) size 15 bold True color "#e0524a" xalign 1.0
            text PHONE_NAMES[c["who"]] size 22 bold True color PHONE_COLORS[c["who"]]
            text (first if len(first) <= 90 else first[:88] + "…") size 19 color PHONE_INK substitute False
            if c["state"] == "open" and not persistent.phone_relaxed:
                fixed:
                    xsize 468 ysize 6
                    add Solid("#e6e8f0")
                    add DynamicDisplayable(live_bar, c["key"], 468)
            text _("Click to open the phone") size 14 color PHONE_GREY

screen live_open_view():
    $ shown = live_shown()
    $ oc = live_current()
    $ who = oc["who"] if oc is not None else "klara"
    use phone_device((_("Notes") if live_notes_open else PHONE_NAMES[who]), (None if live_notes_open else who), (_("What you told Klara") if live_notes_open else (_("replying") if oc is not None and oc["state"] == "open" else _("mobile"))), "✎"):
        vbox:
            xsize PHONE_CONTENT_W spacing 10
            if len(shown) > 1 and not live_notes_open:
                hbox:
                    spacing 8
                    for c in shown:
                        $ is_open = (oc is not None and c["key"] == oc["key"])
                        button:
                            padding (14, 6, 14, 8)
                            background Frame(Transform("gui/handset/tab.png", matrixcolor=TintMatrix(PHONE_COLORS[c["who"]])) if is_open else "gui/handset/tab.png", 20, 20)
                            hover_background Frame("gui/handset/chip_hover.png", 20, 20)
                            action [SetVariable("live_open", c["key"]), SetVariable("live_notes_open", False)]
                            hbox:
                                spacing 6
                                text PHONE_NAMES[c["who"]] size 17 bold True color ("#ffffff" if is_open else PHONE_COLORS[c["who"]])
                                if c["state"] == "open":
                                    text "•" size 17 color ("#ffffff" if is_open else "#e0524a")
            if live_notes_open:
                use live_notes_list(12)
            elif oc is not None:
                use live_chat_view(oc)
    ## Beside the phone: Notes, and putting it away.
    vbox:
        xpos PHONE_SIDE_X yalign 0.5 spacing 18
        textbutton (_("Back to the chat") if live_notes_open else _("Notes: what you told Klara")):
            action ToggleVariable("live_notes_open")
            text_size 26 text_color "#e6e8f5" text_hover_color "#ffe2a8"
        textbutton _("Put the phone away"):
            action [SetVariable("live_notes_open", False), Hide("live_phone_open")]
            text_size 26 text_color "#f2c46d" text_hover_color "#ffe2a8"
        if live_waiting():
            text _("Her timer keeps running while the phone's away.") size 20 color "#9aa0b8" italic True


screen live_phone_open():
    modal True
    zorder 86
    ## Under a modal screen the notification's timer stops, so the open phone runs the clock itself.
    if live_chats:
        timer 0.2 repeat True action Function(live_tick, _update_screens=False)
    use phone_backdrop
    use live_open_view
    key "game_menu" action [SetVariable("live_notes_open", False), Hide("live_phone_open")]
