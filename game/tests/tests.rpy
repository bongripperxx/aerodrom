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
