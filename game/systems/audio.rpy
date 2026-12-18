## Sound. Placeholder music and ambience, the same files as Passport Virgin's (made by its tools/make_audio.py).
## A real file with the same name replaces one; a missing file is silent.
##   music     the airport's own lo-fi on the map and in empty places; each woman's theme in her scenes.
##   ambience  a looping bed for each place.

init -1 python:
    renpy.music.register_channel("ambience", mixer="sfx", loop=True)

define config.main_menu_music = "audio/music/menu.ogg"
define config.main_menu_stop_channels = ["movie", "sound", "voice", "ambience"]

define THEMES = {
    "morgan": "audio/music/morgan.ogg",   # solo piano, a slow waltz
    "kiki": "audio/music/kiki.ogg",       # city pop
    "simone": "audio/music/simone.ogg",   # hotel-bar jazz
    "ema": "audio/music/bar.ogg",         # café jazz piano
    }
define SOFT_THEMES = {"kiki": "audio/music/kiki_soft.ogg"}

define PLACE_AMBIENCE = {
    "gate_b12": "airport", "florist": "airport", "newsstand": "airport", "duty_free": "shop", "food_court": "airport",
    "cafe": "cafe", "bar": "bar_crowd", "library": "room", "terrace": "outdoor", "lounge": "hotel_bar",
    "lounge_cellar": "room", "skyline": "room", "popcon": "shop", "gate_c30": "room", "restroom": "room",
    "plane": "plane", "arrivals": "airport",
    }
define PLACE_MUSIC = {"bar": "audio/music/bar.ogg"}

init python:

    def play_place(loc):
        amb = PLACE_AMBIENCE.get(loc)
        if amb:
            renpy.music.play("audio/ambience/%s.ogg" % amb, channel="ambience", fadein=1.5, if_changed=True)
        renpy.music.play(PLACE_MUSIC.get(loc, "audio/music/airport.ogg"), channel="music", fadein=2.0, if_changed=True)

    def play_theme(w, soft=False):
        f = SOFT_THEMES.get(w) if soft else None
        renpy.music.play(f or THEMES[w], channel="music", fadein=2.0, if_changed=True)

    def music_off(fade=3.0):
        renpy.music.stop(channel="music", fadeout=fade)

    def sfx(name):
        renpy.sound.play("audio/sfx/%s.ogg" % name)
