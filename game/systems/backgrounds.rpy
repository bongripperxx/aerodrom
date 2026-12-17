## Backgrounds. Every file in game/images/bg/ is an image of the same name (bg_gate_b12.webp is "bg_gate_b12").
## They are placeholders drawn by tools/make_backgrounds.py; a real picture with the same name replaces one.

image main_menu_bg = Fixed("images/bg/bg_title.webp", Solid("#0b0d1c66"))
image game_menu_bg = Transform("images/bg/bg_gate_b12.webp", matrixcolor=BrightnessMatrix(-0.45) * SaturationMatrix(0.6))
image bg_black = Solid("#05060c")
