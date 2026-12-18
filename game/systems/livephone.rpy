## The phone, live. While you're out on the concourse or talking to one of them, Klara and the women who have
## your number text you, and the texts wait on the right of the screen with a bar that runs down (about twenty
## seconds; Preferences > Phone: no rush stops it). The game doesn't stop for them: keep reading her, or answer.
##
## Replies go to whoever's chat is open. With two chats waiting, the newest one opens on top, and every
## suggested reply is on the keyboard, so it's easy to send one woman's answer to the other, or to Klara
## (a wrong chat; the dot on a reply is the colour of the chat it was meant for). What you tell Klara goes in
## Notes, and she asks again later. Morgan and Simone notice when you text in front of them.
##
## The texts themselves are in story/texts.rpy. live_arm() (from visit() in script.rpy) picks the next one.

init -1 python:
    renpy.music.register_channel("phone", mixer="sfx", loop=False)

define LIVE_TIMER = 20.0    # seconds to answer
define LIVE_GAP = 20        # game minutes between two live texts
define PHONE_COLORS = {"klara": "#1f8f84", "morgan": "#6b3fc4", "kiki": "#d0408f", "simone": "#b8661f"}
define PHONE_NAMES = {"klara": "Klara ❤", "morgan": "Morgan 🖤", "kiki": "Kiki 💗", "simone": "Simone"}
## Texting in front of her: once a visit, she notices.
define PHONE_MANNERS = {
    "morgan": _("Morgan watches you text. She doesn't say anything. That's worse."),
    "simone": _("Simone, without looking: \"Put it away or put it on speaker.\""),
    }

default live_t = 0.0            # seconds of play since the first live text (counts only while you're in the game)
default live_chats = []         # chats on the phone now, oldest first (see live_new)
default live_open = None        # key of the chat you're replying to
default live_log = {}           # who -> [(kind, text)]: "in", "out", or "seen"
default live_sent = set()       # texts already sent tonight (ids from LIVE_TEXTS)
default live_last = 0           # game clock of the last live text
default live_with = None        # the woman you're with right now
default live_noticed = set()    # who's seen you texting, this visit
default live_n = 0
default live_tip = True         # the one-line tip, on the very first live text
default live_notes_open = False
default live_peek = False       # opened while an event picture is up
## What you told Klara: [(time, key, value)]. ledger_get(key) is the last thing you said about it.
default ledger = []
default klara_seen = 0          # texts of hers you left on seen; every second one costs suspicion
default persistent.phone_relaxed = False

init python:
    import time as _time

    class _LiveWall(object):
        last = None
    live_wall = _LiveWall()

    def ledger_get(key):
        for t, k, v in reversed(store.ledger):
            if k == key:
                return v
        return None

    def ledger_add(key, value):
        if ledger_get(key) == value:
            return
        store.ledger.append((clock_text(), key, value))
        if key == "battery" and value == "low":
            store.battery_low_at = store.clock

    def ledger_text(key, value):
        return LEDGER.get(key, {}).get(value, (value, value))[0]

    def ledger_short(key, value):
        return LEDGER.get(key, {}).get(value, (value, value))[1]

    def live_log_add(who, kind, text):
        store.live_log.setdefault(who, []).append((kind, text))
        if who in WOMEN and kind == "in":
            text_her(who, text)

    def live_chat(key):
        for c in store.live_chats:
            if c["key"] == key:
                return c
        return None

    def live_current():
        return live_chat(store.live_open)

    def live_waiting():
        return [c for c in store.live_chats if c["state"] == "open"]

    def live_shown():
        return [c for c in store.live_chats if c["state"] != "coming"]

    def live_fix_open():
        cur = live_current()
        waiting = live_waiting()
        if cur is not None and cur["state"] == "open":
            return
        if waiting:
            store.live_open = waiting[-1]["key"]
        elif cur is None:
            shown = live_shown()
            store.live_open = shown[-1]["key"] if shown else None

    def live_new(who, spec, delay):
        store.live_n += 1
        c = {"key": store.live_n, "id": spec["id"], "who": who, "msgs": list(spec["msgs"]),
             "replies": list(spec["replies"]), "ignore": dict(spec.get("ignore", {})),
             "arrive": dict(spec.get("arrive", {})), "due": store.live_t + delay, "deadline": None,
             "state": "coming", "back": [], "end": 0.0}
        store.live_chats.append(c)
        return c

    def live_arrive(c):
        c["state"] = "open"
        for m in c["msgs"]:
            live_log_add(c["who"], "in", m)
        c["deadline"] = store.live_t + LIVE_TIMER
        store.live_open = c["key"]
        a = c["arrive"]
        if a.get("money"):
            earn(a["money"], a.get("why"))
        if a.get("flag"):
            store.flags.add(a["flag"])
        if not in_test():
            renpy.sound.play("audio/sfx/buzz.ogg", channel="phone")

    def live_finish(c, back):
        """Done with this chat: her answer comes in a moment later, then the chat goes."""
        c["state"] = "done"
        t = store.live_t + 1.2
        for line in back:
            c["back"].append((t, line))
            t += 1.4
        c["end"] = t + 3.0

    def _live_effects(who, r):
        """What a reply does, sent to the chat it was meant for."""
        back = list(r.get("back", []))
        if who == "klara":
            sus = r.get("sus", 0)
            chk = r.get("check")
            if chk:
                told = ledger_get(chk[0])
                if told is not None and told != chk[1]:
                    sus += 1
                    back = [LEDGER_MISMATCH % ledger_short(chk[0], told)]
                else:
                    ledger_add(chk[0], chk[1])
            if r.get("fact"):
                ledger_add(*r["fact"])
            ## She thinks your phone's about to die, and you're texting her every ten minutes.
            if ledger_get("battery") == "low" and "battery_caught" not in store.flags and store.clock >= store.battery_low_at + 30:
                store.flags.add("battery_caught")
                sus += 1
                back.append(_("also for someone on 9% you're VERY online tonight 🤨"))
            if sus:
                suspect(sus)
        else:
            n = r.get("pts", 0)
            if n > 0:
                point(who, n)
            elif n < 0:
                cool(who, -n)
        if r.get("money"):
            earn(r["money"])
        if r.get("flag"):
            store.flags.add(r["flag"])
        return back

    def _live_seen_by(who_to):
        w = store.live_with
        if w in PHONE_MANNERS and w not in store.live_noticed and w != who_to and not closed(w):
            store.live_noticed.add(w)
            cool(w)
            renpy.notify(PHONE_MANNERS[w])

    def live_reply(owner_key, i):
        owner = live_chat(owner_key)
        target = live_current()
        if owner is None or target is None or target["state"] != "open" or owner["state"] != "open":
            return
        r = owner["replies"][i]
        live_log_add(target["who"], "out", r["t"])
        _live_seen_by(target["who"])
        store.live_tip = False
        if target is owner:
            live_finish(owner, _live_effects(owner["who"], r))
        else:
            live_wrong(owner, target, r)
        live_fix_open()
        renpy.restart_interaction()

    def live_wrong(owner, target, r):
        """You sent one chat's answer to another."""
        src = "klara" if owner["who"] == "klara" else "woman"
        rec = RECOVER[(target["who"], src)]
        tw = target["who"]
        if tw == "klara":
            suspect(1)
        else:
            cool(tw, 2)
            store.flags.add(tw + "_wrong_chat")
        store.flags.add("wrong_chat")
        renpy.notify(_("Wrong chat!"))
        target["id"] += ":wrong"
        target["msgs"] = [rec["say"] % r["t"]]
        target["replies"] = list(rec["replies"])
        target["ignore"] = dict(rec["ignore"])
        for m in target["msgs"]:
            live_log_add(tw, "in", m)
        target["deadline"] = store.live_t + LIVE_TIMER
        store.live_open = target["key"]

    def live_ignore(c):
        if c["state"] != "open":
            return
        live_log_add(c["who"], "seen", _("Seen %s") % clock_text())
        ig = c["ignore"]
        if c["who"] == "klara":
            if ledger_get("battery") == "low" and store.clock < store.battery_low_at + 90:
                renpy.notify(_("Klara thinks your phone died"))
            elif ig.get("sus"):
                suspect(ig["sus"])
            else:
                store.klara_seen += 1
                if store.klara_seen >= 2:
                    store.klara_seen = 0
                    suspect(1)
                elif persistent.show_points:
                    renpy.notify(_("Klara: left on seen"))
        else:
            if not closed(c["who"]):
                cool(c["who"], ig.get("cool", 1))
        live_finish(c, ig.get("back", []))

    def live_seen_open():
        c = live_current()
        if c is not None:
            live_ignore(c)
            live_fix_open()
            renpy.restart_interaction()

    def live_tick():
        now = _time.time()
        last = live_wall.last
        live_wall.last = now
        if last is None:
            return
        dt = now - last
        if dt <= 0:
            return
        if dt > 0.5:
            dt = 0.2      # the game was paused or in a menu
        store.live_t += dt
        t = store.live_t
        changed = False
        for c in list(store.live_chats):
            if c["state"] == "coming" and c["due"] <= t:
                live_arrive(c)
                changed = True
            elif c["state"] == "open" and not persistent.phone_relaxed and t >= c["deadline"]:
                live_ignore(c)
                changed = True
            for item in list(c["back"]):
                if item[0] <= t:
                    c["back"].remove(item)
                    live_log_add(c["who"], "in", item[1])
                    changed = True
            if c["state"] == "done" and not c["back"] and t >= c["end"]:
                store.live_chats.remove(c)
                changed = True
        if changed:
            if not live_shown():
                store.live_peek = False
                store.live_notes_open = False
            live_fix_open()
            renpy.restart_interaction()

    def live_bar(st, at, key):
        """Her bar, drawn every frame from the live clock."""
        c = live_chat(key)
        if c is None or c["state"] != "open" or c["deadline"] is None or persistent.phone_relaxed:
            return Null(), None
        t = store.live_t
        if live_wall.last is not None:
            t += min(max(0.0, _time.time() - live_wall.last), 0.25)
        frac = min(1.0, max(0.0, c["deadline"] - t) / LIVE_TIMER)
        col = "#e0524a" if frac < 0.3 else PHONE_COLORS[c["who"]]
        return Solid(col, xsize=max(1, int(404 * frac)), ysize=8), 1.0 / 30

    def live_chips():
        """Every reply on the keyboard: (chat key, index, text, colour), oldest chat first."""
        out = []
        for c in live_waiting():
            for i, r in enumerate(c["replies"]):
                out.append((c["key"], i, r["t"], PHONE_COLORS[c["who"]], c["who"]))
        return out

    def live_clear():
        store.live_chats = []
        store.live_open = None
        store.live_peek = False
        store.live_notes_open = False

    ## Who can text now, and what. Called on arrival at a place.
    def live_ok(spec_who):
        if spec_who == "klara":
            return True
        return spec_who in WOMEN and known(spec_who) and not closed(spec_who) and spec_who not in store.women_here_now

    def live_due(e):
        t0, t1 = e["when"]
        if not (t0 <= store.clock <= t1):
            return False
        if e["id"] in store.live_sent:
            return False
        if not all(live_ok(p["who"]) for p in e["parts"]):
            return False
        if e.get("needs") and ledger_get(e["needs"]) is None:
            return False
        if e.get("if") and not e["if"]():
            return False
        return True

    def live_arm(loc):
        """Maybe a text (or two at once) on the way: it arrives a few seconds into this visit."""
        if store.clock >= BOARDING or live_waiting() or any(c["state"] == "coming" for c in store.live_chats):
            return
        if store.live_last and store.clock - store.live_last < LIVE_GAP:
            return
        ws = women_at(loc)
        store.women_here_now = set(ws)
        ## Not in the middle of a hiding-spot scene: Klara already has a way of calling then.
        if any(where(w)[1] and store.stage[w] >= 2 for w in ws):
            return
        ## Of the texts that could come now, the one whose moment runs out first.
        due = [e for e in LIVE_TEXTS if live_due(e)]
        if not due:
            return
        e = min(due, key=lambda e: e["when"][1])
        store.live_sent.add(e["id"])
        store.live_last = store.clock
        delay = renpy.random.uniform(4.0, 9.0)
        made = []
        for p in e["parts"]:
            made.append(live_new(p["who"], p, delay))
            delay += renpy.random.uniform(2.5, 3.5)
        if in_test():
            live_autoplay(made)

    ## Automated tests: answer at once, the way test_pick answers menus.
    def live_autoplay(made):
        for c in made:
            live_arrive(c)
        rnd = store.test_route == "random"
        if rnd and len(made) > 1 and renpy.random.random() < 0.4:
            ## The wrong chat: the first chat's answer, sent to the second.
            store.live_open = made[1]["key"]
            live_reply(made[0]["key"], 0)
        for c in made:
            while c["state"] == "open":
                store.live_open = c["key"]
                if rnd:
                    k = renpy.random.randint(0, len(c["replies"]))
                    if k == len(c["replies"]):
                        live_ignore(c)
                        continue
                else:
                    k = live_best(c)
                live_reply(c["key"], k)
        live_clear()

    def live_best(c):
        best, score = 0, None
        for i, r in enumerate(c["replies"]):
            s = (1 if r.get("good") else 0, r.get("pts", 0) - r.get("sus", 0))
            if score is None or s > score:
                best, score = i, s
        return best

default women_here_now = set()
default battery_low_at = 0


## The panel on the right. Over an event picture it folds into a small notification until you open it.
screen live_phone():
    zorder 85
    if live_chats:
        timer 0.2 repeat True action Function(live_tick, _update_screens=False)
    $ shown = live_shown()
    if shown:
        $ oc = live_current()
        if renpy.get_screen("cg_say") and not live_peek:
            button:
                xalign 1.0 xoffset -24 ypos 118
                padding (26, 14, 26, 16)
                background Frame("gui/phone_card.png", 36, 36)
                hover_background Frame(Transform("gui/phone_card.png", matrixcolor=BrightnessMatrix(-0.06)), 36, 36)
                action SetVariable("live_peek", True)
                hbox:
                    spacing 12
                    text "📱" size 26
                    text (_("%d new") % len(live_waiting()) if live_waiting() else _("Phone")) size 22 color "#1b1d2a" bold True yalign 0.5
        else:
            frame:
                background Frame("gui/phone_card.png", 36, 36)
                xalign 1.0 xoffset -24 ypos 118 xsize 456 padding (26, 18, 26, 22)
                at transform:
                    alpha 0.0 xoffset 40
                    easein 0.25 alpha 1.0 xoffset 0
                vbox:
                    spacing 10
                    hbox:
                        xfill True
                        text "PHONE  ·  " + clock_text() size 18 color "#c8902e" bold True yalign 0.5
                        hbox:
                            xalign 1.0 spacing 14
                            textbutton (_("Chat") if live_notes_open else _("Notes")):
                                action ToggleVariable("live_notes_open")
                                text_size 18 text_color "#7a6a4a" text_hover_color "#c8902e" padding (0, 0)
                            if renpy.get_screen("cg_say"):
                                textbutton _("Hide"):
                                    action SetVariable("live_peek", False)
                                    text_size 18 text_color "#7a6a4a" text_hover_color "#c8902e" padding (0, 0)
                    if len(shown) > 1:
                        hbox:
                            spacing 8
                            for c in shown:
                                $ is_open = (oc is not None and c["key"] == oc["key"])
                                button:
                                    padding (12, 5, 12, 7)
                                    background Solid(PHONE_COLORS[c["who"]] if is_open else "#e6e8f0")
                                    hover_background Solid("#ffe2a8")
                                    action [SetVariable("live_open", c["key"]), SetVariable("live_notes_open", False)]
                                    hbox:
                                        spacing 6
                                        text PHONE_NAMES[c["who"]] size 17 bold True color ("#ffffff" if is_open else PHONE_COLORS[c["who"]])
                                        if c["state"] == "open":
                                            text "•" size 17 color ("#ffffff" if is_open else "#e0524a")
                    if live_notes_open:
                        use live_notes_list(5)
                    elif oc is not None:
                        use live_chat_view(oc)


screen live_chat_view(oc):
    $ who = oc["who"]
    $ waiting = live_waiting()
    vbox:
        spacing 8
        hbox:
            spacing 10
            text (_("Replying to") if oc["state"] == "open" else _("Chat with")) size 18 color "#7b809c" yalign 1.0
            text PHONE_NAMES[who] size 28 bold True color PHONE_COLORS[who]
        if oc["state"] == "open" and not persistent.phone_relaxed:
            fixed:
                xsize 404 ysize 8
                add Solid("#e6e8f0")
                add DynamicDisplayable(live_bar, oc["key"])
        ## The last few lines.
        $ lines = live_log.get(who, [])[-4:]
        vbox:
            spacing 6
            for kind, body in lines:
                if kind == "in":
                    frame:
                        background Solid("#eef0f6")
                        padding (14, 8, 14, 9) xmaximum 380
                        text body size 20 color "#1b1d2a" substitute False
                elif kind == "out":
                    frame:
                        xalign 1.0
                        background Solid("#2b2f4a")
                        padding (14, 8, 14, 9) xmaximum 380
                        text body size 20 color "#ffffff" substitute False
                else:
                    text body size 16 color "#9aa0b8" xalign 1.0 italic True
        if waiting:
            null height 2
            vbox:
                spacing 6
                for ck, i, body, col, cwho in live_chips():
                    button:
                        xfill True
                        padding (12, 8, 12, 9)
                        background Solid("#f4ead8")
                        hover_background Solid("#ffe2a8")
                        action Function(live_reply, ck, i)
                        hbox:
                            spacing 10
                            if persistent.phone_relaxed:
                                text "→ " + WOMAN_NAMES.get(cwho, "Klara") size 16 color col bold True yalign 0.5 min_width 82
                            else:
                                text "●" size 14 color col yalign 0.5
                            text body size 20 color "#1b1d2a" substitute False
            hbox:
                xfill True
                if live_tip:
                    text _("Replies go to the open chat.") size 15 color "#9aa0b8" yalign 0.5
                textbutton _("Leave on seen"):
                    xalign 1.0
                    action Function(live_seen_open)
                    text_size 17 text_color "#7b809c" text_hover_color "#e0524a" padding (0, 0)



## Notes: what you've told Klara tonight, newest first.
screen live_notes_list(n):
    vbox:
        spacing 6
        text _("What you told Klara") size 22 bold True color "#1f8f84"
        if ledger:
            for t, k, v in list(reversed(ledger))[:n]:
                hbox:
                    spacing 10
                    text t size 17 color "#9aa0b8" min_width 52
                    text ledger_text(k, v) size 19 color "#1b1d2a" substitute False xmaximum 330
        else:
            text _("Nothing yet. Keep it that way.") size 19 color "#7b809c" italic True

## The same notes, from the map.
screen ledger_notes():
    modal True
    zorder 82
    add Solid("#000000a0")
    frame:
        background Frame("gui/phone_card.png", 36, 36)
        align (0.5, 0.45) xsize 760 padding (40, 30, 40, 30)
        vbox:
            spacing 16
            use live_notes_list(20)
            textbutton _("Close") action Hide("ledger_notes") xalign 1.0 text_color "#7a6a4a" text_hover_color "#c8902e"
    key "game_menu" action Hide("ledger_notes")
