## Automated playthroughs (not part of the game; not shipped). Run them with tools/run_tests.sh.
##   perfect    the best route (go wherever one of them is ready, as the texts say), every menu answered with
##              its first choice and no mistakes: all three women, the Mile High Club Triple Crown, the end card.
##   random_N   random places and random answers, from the start to the end card.

init python:
    def _test_at_end():
        return renpy.get_screen("main_menu") is not None

    def _test_fast():
        _preferences.text_cps = 0
        _preferences.transitions = 0
        _preferences.skip_unseen = True
        _preferences.skip_after_choices = True
        renpy.config.skip_delay = 1

label test_perfect:
    $ _test_fast()
    $ player_name = "Test"
    $ test_pick = "first"
    $ flags.add("test_no_mistakes")
    $ test_route = "smart"
    call intro
    jump hub

## Ignore Klara in the Skyline Lounge, and every time after.
label test_ignore:
    $ _test_fast()
    $ player_name = "Test"
    $ test_pick = ["Answer it", "Tell her everything"]
    $ flags.add("test_no_mistakes")
    $ test_route = "smart"
    call intro
    jump hub

## Nobody at the airport, say nothing on the plane: the secret ending with Klara.
label test_secret:
    $ _test_fast()
    $ player_name = "Test"
    $ test_pick = ["Go with her", "Tell her everything", "Call Klara"]
    $ test_route = []
    call intro
    jump hub

## The Skyline Lounge at nine, after answering Klara at six.
label test_ema_later:
    $ _test_fast()
    $ player_name = "Test"
    $ test_pick = "first"
    $ test_route = ["skyline", "restroom", "skyline"]
    call intro
    $ clock = 21 * 60
    jump hub

## The three scenes where two of them share a place, a missed rendezvous and its second chance, then the
## smart route to an ending.
label test_together:
    $ _test_fast()
    $ player_name = "Test"
    $ test_pick = "first"
    $ flags.add("test_no_mistakes")
    call intro
    $ clock = 18 * 60 + 50
    call visit("duty_free")
    $ clock = 20 * 60 + 5
    call visit("food_court")
    $ clock = 21 * 60 + 25
    $ evidence.update(["lipstick", "perfume"])
    call visit("duty_free")
    $ stage["morgan"] = 2
    $ points["morgan"] = 4
    $ rdv["morgan"] = (20 * 60 + 40, 21 * 60 + 40)
    $ rdv_tries["morgan"] = 1
    $ clock = 21 * 60 + 41
    call women_phone
    $ test_together_ok = ("duo_kiki_simone" in flags and "duo_kiki_morgan" in flags and "duo_morgan_simone" in flags
        and "morgan_stood_up" in flags and rdv_tries["morgan"] == 2 and "morgan" in rdv)
    call visit(where("morgan")[0])
    $ persistent.test_together_ok = test_together_ok and "morgan_stood_up_said" in flags
    $ test_route = "smart"
    jump hub

default test_together_ok = False

## Security's round: hide in the right place, talk your way out once, then get caught three times and reported
## (Simone's rendezvous is locked); with him at the other end of the airport, nobody comes.
label test_guard:
    $ _test_fast()
    $ player_name = "Test"
    $ test_pick = "first"
    call intro
    $ test_guard_round = (guard_place(18 * 60 + 5) == "skyline" and guard_place(21 * 60 + 10) == "gate_c30"
        and guard_next(21 * 60 + 10) == (21 * 60 + 20, "skyline"))
    $ money = 30
    $ clock = 19 * 60 + 5
    call guard_round("kiki")
    $ test_guard_hid = "guard_dodged" in flags and guard_caught == 0
    ## Menu captions are matched before interpolation: the three hiding places are "[hd_...]".
    $ test_pick = ["[hd_"]
    call guard_round("kiki")
    $ test_guard_talk = guard_caught == 0 and guard_seen == 1
    $ test_pick = ["[hd_good", "talk your way", "note", "Evening", "Me again"]
    $ clock = 19 * 60 + 5
    call guard_round("kiki")
    $ clock = 19 * 60 + 25
    call guard_round("simone")
    python:
        for w in WOMEN:
            stage[w] = 2
            met_at[w] = 18 * 60
        rdv["simone"] = (21 * 60 + 30, 22 * 60 + 30)
        rdv_tries["simone"] = 1
    $ clock = 21 * 60 + 5
    call guard_round("morgan")
    $ test_guard_report = (guard_caught == 3 and "guard_report" in flags and "simone" not in rdv
        and "simone_locked" in flags and "morgan_locked" not in flags and money == 30)
    $ clock = 20 * 60 + 5
    call guard_round("kiki")
    $ persistent.test_guard_ok = (test_guard_round and test_guard_hid and test_guard_talk and test_guard_report
        and guard_caught == 3)
    $ test_pick = "first"
    $ test_route = []
    jump hub

default test_guard_round = False
default test_guard_hid = False
default test_guard_talk = False
default test_guard_report = False

label test_random:
    $ _test_fast()
    $ player_name = "Test"
    $ test_route = "random"
    call intro
    jump hub

testcase perfect:
    click "I am 18 or older" until eval (renpy.get_screen("main_menu") is not None) timeout 60
    run Start("test_perfect")
    pause 0.5
    run Skip()
    advance until eval _test_at_end() timeout 900
    assert eval ("mile_triple" in persistent.endings)

testcase ignore_klara:
    click "I am 18 or older" until eval (renpy.get_screen("main_menu") is not None) timeout 60
    run Start("test_ignore")
    pause 0.5
    run Skip()
    advance until eval _test_at_end() timeout 900
    assert eval ("caught" in persistent.endings or "got_away" in persistent.endings or "mile_triple" in persistent.endings or "mile_high" in persistent.endings)

testcase secret:
    click "I am 18 or older" until eval (renpy.get_screen("main_menu") is not None) timeout 60
    run Start("test_secret")
    pause 0.5
    run Skip()
    advance until eval _test_at_end() timeout 900
    assert eval ("secret_klara" in persistent.endings)

testcase together:
    click "I am 18 or older" until eval (renpy.get_screen("main_menu") is not None) timeout 60
    run Start("test_together")
    pause 0.5
    run Skip()
    advance until eval _test_at_end() timeout 900
    assert eval persistent.test_together_ok

testcase ema_later:
    click "I am 18 or older" until eval (renpy.get_screen("main_menu") is not None) timeout 60
    run Start("test_ema_later")
    pause 0.5
    run Skip()
    advance until eval _test_at_end() timeout 900

testcase guard:
    click "I am 18 or older" until eval (renpy.get_screen("main_menu") is not None) timeout 60
    run Start("test_guard")
    pause 0.5
    run Skip()
    advance until eval _test_at_end() timeout 900
    assert eval persistent.test_guard_ok

testcase random_1:
    $ config.auto_choice_delay = 0.02
    $ renpy.random.seed(1)
    click "I am 18 or older" until eval (renpy.get_screen("main_menu") is not None) timeout 60
    run Start("test_random")
    pause 0.5
    run Skip()
    advance until eval _test_at_end() timeout 900

testcase random_2:
    $ config.auto_choice_delay = 0.02
    $ renpy.random.seed(2)
    click "I am 18 or older" until eval (renpy.get_screen("main_menu") is not None) timeout 60
    run Start("test_random")
    pause 0.5
    run Skip()
    advance until eval _test_at_end() timeout 900

testcase random_3:
    $ config.auto_choice_delay = 0.02
    $ renpy.random.seed(3)
    click "I am 18 or older" until eval (renpy.get_screen("main_menu") is not None) timeout 60
    run Start("test_random")
    pause 0.5
    run Skip()
    advance until eval _test_at_end() timeout 900

testcase random_4:
    $ config.auto_choice_delay = 0.02
    $ renpy.random.seed(4)
    click "I am 18 or older" until eval (renpy.get_screen("main_menu") is not None) timeout 60
    run Start("test_random")
    pause 0.5
    run Skip()
    advance until eval _test_at_end() timeout 900

## The shops and the gifts: a black rose for Morgan, an axolotl for Kiki, slippers for Simone, each her favourite;
## sunflowers for Klara at arrivals. Then the smart route to an ending.
label test_shops:
    $ _test_fast()
    $ player_name = "Test"
    $ test_pick = "first"
    $ flags.add("test_no_mistakes")
    call intro
    $ clock = 19 * 60
    $ money = 100
    $ test_buy = ["black_rose", "sunflowers", "axolotl", "slippers"]
    call visit("florist")
    call visit("newsstand")
    $ test_shops_paid = (money == 100 - 12 - 18 - 8 - 15 and bag == ["black_rose", "sunflowers", "axolotl", "slippers"])
    ## Sunflowers are for Klara: move them to the end of the bag, so each woman is offered her own gift first.
    $ bag.remove("sunflowers")
    $ bag.append("sunflowers")
    python:
        for w in WOMEN:
            stage[w] = 1
            met_at[w] = clock - 60
            points[w] = 5
    call woman("morgan")
    call woman("kiki")
    call woman("simone")
    $ test_shops_loved = all(("loved_gift_" + w) in flags for w in WOMEN) and bag == ["sunflowers"]
    $ test_shops_points = all(points[w] >= 5 + 3 for w in WOMEN)
    $ suspicion = 2
    call klara_gifts
    $ persistent.test_shops_ok = test_shops_paid and test_shops_loved and test_shops_points and suspicion == 1 and not bag
    $ test_route = "smart"
    jump hub

default test_shops_paid = False
default test_shops_loved = False
default test_shops_points = False

testcase shops:
    click "I am 18 or older" until eval (renpy.get_screen("main_menu") is not None) timeout 60
    run Start("test_shops")
    pause 0.5
    run Skip()
    advance until eval _test_at_end() timeout 900
    assert eval persistent.test_shops_ok

## The live phone, with the real panel and real clicks: Klara and Kiki text at once; Klara's answer goes to
## Kiki by mistake; fix it with Kiki, answer Klara properly; then Klara checks the dinner story.
label test_live:
    $ player_name = "Test"
    $ clock = 20 * 60
    $ stage["kiki"] = 1
    $ points["kiki"] = 10
    $ here = "terrace"
    $ ledger_add("dinner", "tuna")
    scene bg_terrace
    show screen clock_hud
    show screen live_phone
    python:
        e = [x for x in LIVE_TEXTS if x["id"] == "col_kiki"][0]
        live_new("klara", e["parts"][0], 0.5)
        live_new("kiki", e["parts"][1], 1.5)
    "The terrace. Snow comes in sideways under the heat lamp."
    "Two pilots share a lighter and don't talk."
    $ clock = 21 * 60 + 30
    python:
        e = [x for x in LIVE_TEXTS if x["id"] == "kl_check_dinner"][0]
        live_new("klara", e["parts"][0], 0.3)
    "The snow keeps coming."
    "Somewhere out there a plane lands that isn't mine."
    return

testcase live_phone:
    click "I am 18 or older" until eval (renpy.get_screen("main_menu") is not None) timeout 60
    pause 1.0
    run Start("test_live")
    pause 3.0
    screenshot "05_live_phone.png"
    ## The notification; a click opens the phone. Kiki's chat is open (the newest); this is Klara's answer.
    click "Open the phone"
    pause 0.8
    screenshot "05b_live_phone_open.png"
    click "Love you more. See you at arrivals."
    pause 1.0
    assert eval ("kiki_wrong_chat" in flags and points["kiki"] == 8)
    screenshot "06_wrong_chat.png"
    click "My mum. I text my mum like that."
    pause 0.5
    click "Two hours. Keep the champagne cold."
    pause 2.0
    assert eval (points["kiki"] == 9 and suspicion == 0 and not live_waiting())
    pause 4.0
    advance
    pause 0.5
    advance
    pause 2.0
    ## She asks what you ate; you said tuna, and now you say ramen.
    click "Open the phone"
    pause 0.5
    click "Ramen. It was fine."
    pause 3.0
    screenshot "07_ledger_check.png"
    assert eval (suspicion == 1)
    click "Notes"
    pause 0.5
    screenshot "08_notes.png"

## The flight plan, without the phone screen. A: Morgan and Kiki both at 00:10 and Simone during her supper;
## pick Morgan, give Kiki 00:50 (which Simone also has), pick Kiki, give Simone 01:30: all three after all.
## B: Kiki at 01:15 is asleep. C: Simone at 01:15 (Klara's message read late), then Morgan smells her.
label test_flight:
    $ _test_fast()
    $ player_name = "Test"
    $ test_pick = "first"
    python:
        for w in WOMEN:
            stage[w] = 3
    scene bg_plane_cabin
    $ flight_setup(list(WOMEN))
    $ flight_plan.update({"morgan": 10, "kiki": 10, "simone": 50})
    call mile_flight(list(WOMEN))
    $ test_flight_a = (flight_done == ["morgan", "kiki", "simone"] and flight_tries == {"kiki": 2, "simone": 2}
        and "mile_triple" in endings_this_run)
    $ endings_this_run = []
    $ flight_setup(list(WOMEN))
    $ flight_plan.update({"kiki": 75, "morgan": 90, "simone": None})
    call mile_flight(list(WOMEN))
    $ test_flight_b = (flight_done == ["morgan"] and "kiki" in flight_out and "flight_kiki_asleep" in flags
        and "mile_high" in endings_this_run)
    $ endings_this_run = []
    $ suspicion = 0
    $ flight_setup(list(WOMEN))
    $ flight_plan.update({"simone": 75, "morgan": 90, "kiki": None})
    call mile_flight(list(WOMEN))
    $ test_flight_c = (flight_done == ["simone"] and "morgan" in flight_out and suspicion == 1
        and "mile_high" in endings_this_run)
    $ persistent.test_flight_ok = test_flight_a and test_flight_b and test_flight_c
    $ persistent.test_flight_parts = (test_flight_a, test_flight_b, test_flight_c)
    return

default test_flight_a = False
default test_flight_b = False
default test_flight_c = False

testcase flight:
    click "I am 18 or older" until eval (renpy.get_screen("main_menu") is not None) timeout 60
    run Start("test_flight")
    pause 0.5
    run Skip()
    advance until eval _test_at_end() timeout 600
    assert eval persistent.test_flight_ok

## The flight phone itself, with real clicks: Morgan 00:10, Kiki 00:30 then 00:50, Simone 01:30.
label test_flight_ui:
    $ player_name = "Test"
    python:
        for w in WOMEN:
            stage[w] = 3
    $ clock = 24 * 60
    $ flags.add("boarded")
    scene bg_plane_cabin
    $ flight_setup(list(WOMEN))
    call screen flight_phone(list(WOMEN))
    $ persistent.test_flight_ui_ok = (flight_plan == {"morgan": 10, "kiki": 50, "simone": 90})
    return

testcase flight_phone:
    click "I am 18 or older" until eval (renpy.get_screen("main_menu") is not None) timeout 60
    pause 1.0
    run Start("test_flight_ui")
    pause 1.5
    screenshot "09_flight_phone.png"
    click "00:10 reply"
    pause 0.3
    click "Kiki chat"
    pause 0.3
    click "00:30 reply"
    pause 0.3
    click "00:50 reply"
    pause 0.3
    click "Simone chat"
    pause 0.3
    click "01:30 reply"
    pause 0.3
    click "Kiki chat"
    pause 0.3
    click "Plan tab"
    pause 0.5
    screenshot "10_flight_plan.png"
    click "Put the phone away"
    pause 1.0
    assert eval persistent.test_flight_ui_ok

## Screenshots of the gate, the map, a profile card and a phone message.
testcase screens:
    click "I am 18 or older" until eval (renpy.get_screen("main_menu") is not None) timeout 60
    pause 1.5
    screenshot "00_main_menu.png"
    run Start("test_perfect")
    advance until screen "phone_say" timeout 120
    pause 0.8
    screenshot "01_phone.png"
    advance until screen "profile_card" timeout 600
    pause 0.8
    screenshot "02_profile.png"

## The map at 20:40 with two women met, lipstick on the collar, and a CG card.
label test_map:
    $ _test_fast()
    $ player_name = "Test"
    $ clock = 20 * 60 + 40
    $ stage["morgan"] = 2
    $ stage["kiki"] = 1
    $ points["morgan"] = 3
    $ suspicion = 2
    $ evidence.add("lipstick")
    $ klara_done.update(["klara_1", "klara_2"])
    $ here = "terrace"
    $ rdv["morgan"] = (21 * 60, 22 * 60)
    $ inbox["morgan"] = [("18:02", "This is me. Don't save me as anything stupid."), ("20:31", RDV_TEXTS["morgan"] % "21:00")]
    $ inbox["kiki"] = [("18:30", "This is me. Don't save me as anything stupid."), ("20:30", MOVE_TEXTS["kiki"]["cafe"])]
    $ inbox["simone"] = [("19:58", INVITE_TEXTS["simone"])]
    $ money = 84
    $ bag = ["black_rose", "slippers"]
    $ ledger_add("dinner", "tuna")
    scene bg_terrace
    show screen clock_hud
    cg "Snow on her eyelashes. She pulls him down by his scarf, and her mouth is cold for exactly one second. Then it isn't."
    call screen airport_map
    return

testcase map_screen:
    click "I am 18 or older" until eval (renpy.get_screen("main_menu") is not None) timeout 60
    pause 1.0
    run Start("test_map")
    pause 1.5
    screenshot "03_cg_card.png"
    advance until screen "airport_map" timeout 30
    pause 1.5
    screenshot "04_map.png"


## The three shots: every place that has them has all three, and shot() cuts between them (a stand-in sprite shows
## the eye line staying put while she gets bigger).
label test_shots:
    $ _test_fast()
    $ player_name = "Test"
    python:
        test_shots_defined = all(renpy.has_image((b, k), exact=True) for b in SHOT_BGS for k in ("wide", "mid", "close"))
        test_shots_places = all(renpy.has_image(PLACES[k][2], exact=True) for k in PLACES)
        test_shots_seen = []
    scene bg_gate_c30
    show expression Solid("#e0524acc", xysize=(700, 3000)) as test_sprite at in_shot(0.5)
    $ test_shots_seen.append(current_shot())
    "Wide."
    $ shot("mid")
    $ test_shots_seen.append(current_shot())
    "Mid."
    $ shot("close")
    $ test_shots_seen.append(current_shot())
    "Close."
    $ shot("wide")
    $ test_shots_seen.append(current_shot())
    scene bg_restroom
    $ shot("mid")
    $ test_shots_seen.append(current_shot())
    $ persistent.test_shots_ok = (test_shots_defined and test_shots_places
        and test_shots_seen == ["wide", "mid", "close", "wide", "wide"])
    return

testcase shots:
    click "I am 18 or older" until eval (renpy.get_screen("main_menu") is not None) timeout 60
    pause 1.0
    run Start("test_shots")
    pause 1.0
    screenshot "10_shot_wide.png"
    advance
    pause 1.0
    screenshot "11_shot_mid.png"
    advance
    pause 1.0
    screenshot "12_shot_close.png"
    advance until eval _test_at_end() timeout 60
    assert eval persistent.test_shots_ok


## Texting in the story: the phone opens over the scene out of focus, your thoughts and the choices sit beside
## it, and it's put away when someone in the room speaks.
label test_phone_story:
    $ player_name = "Test"
    $ persistent.test_phone_story_ok = False
    scene bg_gate_b12
    phone "{b}Klara ❤{/b}\nBoarding soon?? Champagne is in the fridge. I have a question for you at midnight 😘"
    $ test_phone_a = phone_story_open and phone_thread == "klara"
    menu:
        th "A question. At midnight."
        "Look at the lock screen a little longer":
            th "Klara. My girlfriend of four years."
        "Guess the question":
            th "It's either \"do you want to move here\" or \"who is Dentist.\""
    $ test_phone_b = phone_story_open
    phone "{b}You{/b}\nboarding soon. love you"
    phone "{b}4 missed calls · Klara ❤{/b}\nKlara ❤: ??? why aren't you answering"
    $ test_phone_c = live_log["klara"][-3:] == [("out", "boarding soon. love you"), ("sys", "4 missed calls"), ("in", "??? why aren't you answering")]
    agent "AW 318 is delayed. Meal vouchers at the desk."
    $ persistent.test_phone_story_ok = test_phone_a and test_phone_b and test_phone_c and not phone_story_open and not renpy.get_screen("phone_story")
    return

default test_phone_a = False
default test_phone_b = False
default test_phone_c = False

testcase phone_story:
    click "I am 18 or older" until eval (renpy.get_screen("main_menu") is not None) timeout 60
    pause 1.0
    run Start("test_phone_story")
    pause 1.0
    screenshot "13_phone_story.png"
    advance
    pause 1.0
    screenshot "14_phone_choice.png"
    click "Guess the question"
    pause 0.5
    screenshot "15_phone_thought.png"
    advance until eval _test_at_end() timeout 60
    assert eval persistent.test_phone_story_ok
