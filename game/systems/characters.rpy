## Who speaks. Each name sits in a pill of the speaker's colour (gui/namebox.png, tinted), as in Passport Virgin.
## The player's thoughts are in italics with no name.

init offset = -1

init python:
    NAME_COLOR = {"Morgan": "#b48cff", "Kiki": "#ff8fd0", "Simone": "#f0a868", "Klara": "#6fd3c7", "Ema": "#e07a8f"}

    def name_tag(color):
        return dict(who_color="#0e1226",
            namebox_background=Frame(Transform("gui/namebox.png", matrixcolor=TintMatrix(color)), 28, 0, 28, 0))

define adv = Character(kind=adv)

define p = Character("[player_name]", **name_tag("#f2c46d"))
define th = Character(None, what_italic=True, what_color="#c8d2ff")
define mo = Character("Morgan", **name_tag("#b48cff"))
define ki = Character("Kiki", **name_tag("#ff8fd0"))
define si = Character("Simone", **name_tag("#f0a868"))
define kl = Character("Klara", **name_tag("#6fd3c7"))
define em = Character("Ema", **name_tag("#e07a8f"))
define em_q = Character(_("Woman in the trench coat"), **name_tag("#e07a8f"))
## Before the player knows her name.
define mo_q = Character(_("Woman in black"), **name_tag("#b48cff"))
define ki_q = Character(_("Pastel girl"), **name_tag("#ff8fd0"))
define si_q = Character(_("Woman in the camel coat"), **name_tag("#f0a868"))

define agent = Character(_("Gate agent"), **name_tag("#cfd3e6"))
define pa = Character(_("Announcement"), what_italic=True, **name_tag("#9fb6ff"))
define barman = Character(_("Deano"), **name_tag("#cfd3e6"))
define barista = Character(_("Barista"), **name_tag("#cfd3e6"))
define guard = Character(_("Security"), **name_tag("#cfd3e6"))
define fa = Character(_("Rui"), **name_tag("#cfd3e6"))
define captain = Character(_("Captain"), what_italic=True, **name_tag("#9fb6ff"))
define chat = Character(_("Stream chat"), **name_tag("#ff8fd0"))
define minor = Character(None, **name_tag("#cfd3e6"))
define gaz = Character(_("Gaz"), **name_tag("#cfd3e6"))
define stag = Character(_("Stag party"), **name_tag("#cfd3e6"))
define mira = Character(_("Mira"), **name_tag("#e6d3b3"))
define ivo = Character(_("Ivo"), **name_tag("#b3c7e6"))
define pilot = Character(_("Off-duty pilot"), **name_tag("#cfd3e6"))

## Stage directions: shown only while Preferences > Stage directions is on.
define sd = Character(None, what_italic=True, what_color="#b9bfd9", what_size=30,
    condition="persistent.show_directions")

## Event pictures (CGs) that don't exist yet: a framed card in the middle of the screen says what it shows.
define cg = Character(None, screen="cg_say", what_style="cg_text")

style cg_text is default:
    size 34
    color "#f3ecdf"
    italic True
    text_align 0.5
    xalign 0.5
    xsize 1180
    line_spacing 6

## Phone: notifications and messages, a white card at the top of the screen.
define phone = Character(None, screen="phone_say", what_style="phone_text")

style phone_text is default:
    size 32
    color "#1b1d2a"
    xpos 0
    ypos 0
    xanchor 0.0
    yanchor 0.0
    xsize 812
    text_align 0.0

## Sprites, once they exist. Every file images/char/<who>_<outfit>_<expression>.webp is the image
## "<who> <outfit> <expression>". Until then the women are only voices and the profile cards.
init python:
    for _f in renpy.list_files():
        if _f.startswith("images/char/") and _f.endswith(".webp") and "@" not in _f:
            renpy.image(tuple(_f[len("images/char/"):-len(".webp")].split("_")), _f)
