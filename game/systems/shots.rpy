## Three shots of every place where someone can stand with you: the camera moves in, the room stays the same.
##
##   wide    bg_<place>          the whole room. You arrive here; she's small, full length, if she's in it.
##   mid     bg_<place> mid      closer, towards where she is: you're talking. Her from the knees up.
##   close   bg_<place> close    right up to her: the wall or window behind her, out of focus. Her from the chest up.
##
## Files: game/images/bg/bg_<place>.webp, bg_<place>_mid.webp, bg_<place>_close.webp (art/backgrounds.md has the
## prompts). Until a mid or close picture exists, the wide one stands in for it, zoomed (and blurred for close).
##
## Every picture is drawn from standing eye height with a level camera, so the horizon (the eye line) is at the same
## height in all three; a sprite shown "at in_shot()" keeps her eyes on that line and only changes size, which is
## what makes the cut look like a zoom.

## Places with all three shots. The rest (Restrooms, the two kiosks, the moving walkway, the title) have one.
define SHOT_BGS = (
    "bg_gate_b12", "bg_terrace", "bg_library", "bg_cafe", "bg_duty_free", "bg_food_court", "bg_bar",
    "bg_lounge", "bg_lounge_cellar", "bg_skyline", "bg_popcon", "bg_gate_c30",
    "bg_plane_cabin", "bg_plane_lavatory", "bg_arrivals", "bg_klara_flat",
    )
## The stand-in until the real picture exists: (zoom, blur) on the wide picture.
define SHOT_STANDIN = {"mid": (1.45, 0), "close": (2.1, 14)}
## Extra soft-focus on the real close pictures (some came out sharper than others). 0 = as drawn.
define SHOT_CLOSE_BLUR = 4

## Eye line: how far down the screen the horizon is in every shot, and how far down a sprite her eyes are.
define EYE_LINE = 0.42
define SPRITE_EYES = 0.065
## Sprite zoom in each shot, for full-length sprites about 3,000 px tall (tune when Noa's sprites are in).
define SHOT_SPRITE = {"wide": 0.24, "mid": 0.5, "close": 1.0}

init 1 python:
    for _b in SHOT_BGS:
        renpy.image((_b, "wide"), _b)
        for _k, (_z, _bl) in SHOT_STANDIN.items():
            _f = "images/bg/%s_%s.webp" % (_b, _k)
            if renpy.loadable(_f):
                renpy.image((_b, _k), Transform(_f, blur=SHOT_CLOSE_BLUR) if _k == "close" and SHOT_CLOSE_BLUR else _f)
            elif _bl:
                renpy.image((_b, _k), Transform(_b, zoom=_z, align=(0.5, 0.45), blur=_bl))
            else:
                renpy.image((_b, _k), Transform(_b, zoom=_z, align=(0.5, 0.45)))

init python:

    def shot_tag():
        """The background showing now (its tag), or None."""
        for t in renpy.get_showing_tags("master"):
            if t.startswith("bg_"):
                return t
        return None

    def current_shot():
        t = shot_tag()
        if t is None or t not in SHOT_BGS:
            return "wide"
        attrs = renpy.get_attributes(t) or ()
        for k in ("mid", "close"):
            if k in attrs:
                return k
        return "wide"

    def shot(kind="wide", trans=None):
        """Cut to the wide, mid or close shot of the place showing now. Does nothing where there's only one."""
        t = shot_tag()
        if t is None or t not in SHOT_BGS or current_shot() == kind:
            return
        renpy.show((t, kind))
        renpy.with_statement(trans or Dissolve(0.35))

    def _in_shot(trans, st, at):
        trans.zoom = SHOT_SPRITE.get(current_shot(), 1.0)
        return 0

## A sprite in the current shot: eyes on the eye line, size from the shot. show morgan smile at in_shot(0.7)
transform in_shot(x=0.5):
    xanchor 0.5 xpos x
    yanchor SPRITE_EYES ypos EYE_LINE
    function _in_shot
