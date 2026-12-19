# Layover: pozadine za Higgsfield

Isto za čitanje i komentare: https://claude.ai/artifact/XAUQMSaTH2jUSEvDDUZvrR (uz prijedlog za mobitel i popis
što još treba).

Svaka prostorija u kojoj netko može stajati s tobom dobiva **3 kadra iste sobe**, da se kamera može "zoomirati"
kad Noa ubaci likove:

| Kadar | Datoteka | Kad se vidi | Lik na ekranu |
|---|---|---|---|
| **Širok** | `bg_<mjesto>.webp` | dolaziš na mjesto, karta, opis | cijela figura, mala |
| **Srednji** | `bg_<mjesto>_mid.webp` | razgovaraš s njom | od koljena gore |
| **Blizu** | `bg_<mjesto>_close.webp` | flert, poljubac, tihi trenuci | od prsa gore, pozadina mutna |

Igra to već zna (`game/systems/shots.rpy`): kad pričaš s njom, kamera sama ode na srednji kadar. **Sve 53 slike su
gotove i u igri (19. 12. 2026)**, popis na dnu.

**Ukupno 53 slike:** 16 prostorija × 3 kadra = 48, plus 5 s jednim kadrom (WC, cvjećarnica, kiosk, loading ekran
terminala, naslovni ekran). Restrooms imaju jedan kadar jer tamo nikad nitko nije s tobom.

## Zašto ovako izgleda svaki prompt

- **Ista visina kamere u sva 3 kadra:** visina očiju osobe koja stoji, kamera ravna (bez nagiba), horizont oko 42 %
  od vrha slike. Onda su oči lika uvijek na horizontu, bez obzira na kadar: lik se samo poveća, i rez izgleda kao
  zoom. U igri je to `EYE_LINE = 0.42`.
- **Sredina prazna** u širokom i srednjem kadru: tamo stoji lik.
- **Bliski kadar je mutan** (plitka dubina polja, 85 mm): kad je lik velik, mutna pozadina sakrije svaku malu razliku
  u perspektivi.
- **Bez ljudi** na svim pozadinama. Likove dodaje Noa.
- **Noć, Silvestrovo, snijeg vani:** igra traje od 17:40 do ponoći, pa sve sobe imaju jedno noćno svjetlo. Nebo
  tamnoplavo, nikad crno.

## Kako je napravljeno (19. 12. 2026)

1. **Higgsfield, samo web stranica** (ugrađeni preglednik u Claude appu), **Seedream 5.5**, 2K, 16:9, jedna slika
   po promptu. Seedream 5.5 na ovom računu (Starter) nema Unlimited, pa su potrošeni krediti: Lovro je to odobrio
   (19. 12. 15:34). 1,5 kredita po slici; ukupno 50 generiranja = 75 kredita (s odbačenima).
2. **Stil:** prvi široki kadar (Gate B12) napravljen je samo iz teksta (STIL bez slike). Svi ostali široki kadrovi
   imaju taj B12 kao Image 1, pa su svi u istom stilu. Lovro je pregledao prve 4 i rekao "napravi odmah sve".
3. **Srednji kadar je izrez širokog** (1,45 ×, horizont ostaje na 42 %), ne posebna slika: Seedream je za srednji
   kadar vraćao gotovo isti kadar kao široki, a jednom dodao čovjeka. Izrez je besplatan i soba je sigurno ista.
   Pretvorba i izrezi: `tools/convert_backgrounds.py` (MID_X pomiče izrez gdje bi sredina prerezala natpis).
4. **Bliski kadar:** Image 1 = široki kadar te sobe (gumb *Reference* na slici), prompt **BLIZU v3** dolje. Prva
   verzija (85 mm, "iza osobe") davala je fotorealistične slike i dvaput nacrtala osobu, pa je prepisana.
   U igri bliski kadar dobije još malo zamućenja (`SHOT_CLOSE_BLUR = 4` u `shots.rpy`).
5. **Datoteke:** master (2720 × 1536) ostaje na Higgsfieldu (popis dolje i u `layover/art/higgsfield/log.tsv` u
   projektnim datotekama). U igri: `game/images/bg/<ime>.webp`, 1920 × 1080 (izrez na točno 16:9), WebP 90.
6. **Natpisi:** ako je slovo krivo, popraviti: *"Edit Image 1. Keep everything exactly the same. Change only the
   sign text to …"*.

## Zajednički blokovi (engleski, ide u svaki prompt)

**STIL** (početak svakog prompta):
```
Image 1 is the style reference: match its art style exactly (clean modern TV-anime background painting, simplified shapes, crisp edges, soft luminous light, colour handling, level of detail). Do not copy its content. Visual novel background, no people.
```

**KAMERA ŠIROK** (kraj širokog kadra):
```
New Year's Eve, night, heavy snow outside; deep navy sky, never black; warm interior light against cool blue snow light. Wide establishing shot, 24 mm lens. Camera at standing eye height, perfectly level, no tilt, vertical lines straight; the horizon line sits about 42% down from the top of the frame. Empty floor in the middle foreground where characters will stand. No people anywhere. 16:9.
```

**SREDNJI** (nije korišten: srednji kadar je izrez širokog, vidi gore; [X] je iz tablice sobe):
```
Image 2 shows this exact place. Keep the same place, furniture, materials, colours, lighting, time of night and art style; add nothing new. Move the camera into the room: a medium shot towards [X], about three metres away, 50 mm lens. Same standing eye height, level camera, horizon about 42% down from the top. Keep the centre of the frame clear: a character will stand there, seen from the knees up. No people. 16:9.
```

**BLIZU v3** (stvarno korišten; Image 1 = široki kadar sobe; [Y] je iz tablice sobe, ponegdje malo precizniji):
```
Image 1 shows this exact place. Hand-painted TV-anime background art exactly like Image 1: flat clean colour areas, simplified shapes, crisp painted edges, no photographic texture, not a photo, not 3D, not realistic. Keep the same place, colours, lighting and time of night. Close-up of one part of this place, seen from two metres away at standing eye height: [Y]. Telephoto view: painted softly out of focus, with simple round anime bokeh circles from the lights. Level camera. The place is empty: no people, no silhouettes, no characters. Nothing in the foreground. 16:9.
```

**BLIZU v1** (prvi plan, ne koristiti: ispada fotografija, a "a person standing" ponekad nacrta osobu):
```
Image 2 shows this exact place. Keep the same place, colours, lighting, time of night and art style. Close shot of what is directly behind a person standing one metre from the camera: [Y]. 85 mm lens, shallow depth of field: the background is softly out of focus, with round bokeh from the lights. Same standing eye height, level camera. Nothing in the foreground. No people. 16:9.
```

## Aerodrom (Terminal 2): 12 prostorija × 3 kadra

### 1. Gate B12 · `bg_gate_b12` (početak igre, glavno mjesto)
**SOBA:**
```
The departure gate B12 of a modern European airport terminal. Rows of grey linked seats with chrome legs; on the left a gate desk with a backlit sign reading "B12" and a smaller line "LISBON · AW 318", a strand of tinsel taped along the desk; on the right a large departures board with rows of small amber lines; at the back a floor-to-ceiling window wall: a white airliner at the jet bridge, snow falling heavily through the floodlights, runway lights beyond. Dark blue carpet, polished floor near the window, a few abandoned paper coffee cups.
```
- **[X] srednji:** `the gate desk with the backlit "B12" sign and the departures board behind it`
- **[Y] blizu:** `the window wall, with the falling snow and the lit windows and wing light of the airliner outside`

### 2. Smokers' terrace · `bg_terrace` (Morgan)
**SOBA:**
```
A small outdoor smokers' terrace on the roof of an airport pier, in a snowstorm. Concrete floor dusted with snow, a waist-high glass fence along the edge, a tall patio heat lamp glowing orange, a metal ashtray post, a small sign "SMOKING AREA". Beyond the fence: the apron with parked airliners under floodlights, snow blowing sideways, green and white runway lights, the glowing windows of the terminal to one side.
```
- **[X] srednji:** `the corner of the glass fence beside the glowing heat lamp, with the runway beyond`
- **[Y] blizu:** `snow blowing past the orange glow of the heat lamp, the runway lights beyond`

### 3. Library · `bg_library` (Morgan, Mira)
**SOBA:**
```
The quiet zone of an airport terminal, furnished like a small library: low bookshelves full of paperbacks, deep armchairs in dark green leather, a wool rug, a brass reading lamp making a warm pool of light beside one armchair, a ball of red wool and knitting needles on the next chair, a large window with snow and distant runway lights, a small sign "QUIET ZONE". Dim, cosy, hushed.
```
- **[X] srednji:** `the green armchair under the brass reading lamp, with a bookshelf behind it`
- **[Y] blizu:** `the bookshelf behind, its spines lit warmly by the reading lamp`

### 4. Café Bean There · `bg_cafe` (Kiki)
**SOBA:**
```
A small, warm airport café called "Bean There": a wooden counter with a chrome espresso machine, a glass pastry case with the last few croissants, a chalk menu board, pendant lamps with warm bulbs, small round tables, a corner table by a big window, a tiny potted Christmas tree on the counter. Through the window: the terminal walkway and snow beyond the far glass.
```
- **[X] srednji:** `the corner table by the window, with the end of the counter at one side`
- **[Y] blizu:** `the espresso machine and the lit pastry case`

### 5. Duty Free · `bg_duty_free` (Simone, Gaz, kupovina)
**SOBA:**
```
A bright, glossy airport duty-free shop: a perfume aisle with mirrored shelves and glowing tester counters, a whole wall of whisky bottles lit from behind like a canyon of amber, a pyramid of gold champagne bottles on a display case, giant chocolate bars, a large "DUTY FREE" sign, festive gold decorations. Polished pale floor.
```
- **[X] srednji:** `the pyramid of gold champagne bottles on its display case, the perfume counter behind`
- **[Y] blizu:** `the backlit wall of whisky bottles, glowing amber`

### 6. Food court · `bg_food_court` (Kiki, Ivo)
**SOBA:**
```
An airport food court at night, half empty: three counters with neon signs "RAMEN 24h", "BURGER LAB" and "POKE·POKE", rows of tables and chairs, paper lanterns over the noodle bar, stacked trays, and by the wall a claw machine full of pastel plush toys, one of them a pink axolotl. Cool fluorescent light mixed with neon colours.
```
- **[X] srednji:** `a table by the noodle bar, with the claw machine beside it`
- **[Y] blizu:** `the glass front of the claw machine, plush toys and its little lights`

### 7. Runway Bar · `bg_bar` (Simone, Ema, Deano)
**SOBA:**
```
An airport cocktail bar with a blue neon sign "RUNWAY BAR": a long bar counter with tall stools and a brass foot rail, back shelves of bottles lit from below, tinsel along the shelves, a small TV over the bar showing a New Year countdown, a big window over the runway in the snow. Moody, warm light.
```
- **[X] srednji:** `the bar counter and two tall stools, the lit bottle shelves behind`
- **[Y] blizu:** `the backlit bottles on the back shelves`

### 8. Aurora Lounge · `bg_lounge` (Simone)
**SOBA:**
```
An upscale airline lounge called "Aurora Lounge" on a mezzanine: low teal velvet sofas, a long gas fireplace with a real flame, a champagne bar with glasses lined up, floor-to-ceiling windows with snow and the apron lights, soft teal and green light rippling across the ceiling like the northern lights, a plain door marked "STAFF ONLY" at the back.
```
- **[X] srednji:** `the teal sofas in front of the fireplace`
- **[Y] blizu:** `the flames of the gas fireplace`

### 9. Champagne store · `bg_lounge_cellar` (Simone; skrovište)
**SOBA:**
```
The champagne store room behind an airport lounge: a long, narrow, cold room, metal racks of champagne bottles up to the ceiling, wooden crates stamped with a champagne house's crest (no readable name), a single bare bulb hanging from the ceiling, a stack of crates in the middle, frost on a metal door, a small sign "STAFF ONLY · 8°C". Cold blue shadows and one warm pool of light under the bulb.
```
- **[X] srednji:** `the stack of wooden crates under the single bare bulb`
- **[Y] blizu:** `the racks of bottles behind, their necks glinting in the bulb light`

### 10. Skyline Lounge (zatvoren) · `bg_skyline` (Ema; skrovište)
**SOBA:**
```
A brand-new airport lounge, finished but not yet open, at night with the main lights off: a long room of new carpet, sofas and armchairs wrapped in clear plastic covers like ghosts, a brass bar with empty shelves, one wall entirely glass from floor to ceiling with green and white runway lights glowing in the snow outside. A single construction work lamp on a tripod is pointed at the ceiling and fills the room with soft amber light. A few paint tins and a hoarding panel by the entrance.
```
- **[X] srednji:** `the brass bar with a plastic-covered sofa beside it`
- **[Y] blizu:** `the glass wall, with the runway lights and the snow outside`

### 11. Pop Con booth · `bg_popcon` (Kiki; skrovište)
**SOBA:**
```
A closed pop-culture convention promo booth inside an airport terminal at night: a giant cardboard cut-out of a friendly mecha robot, smaller cardboard robots, a rack of foam swords, a pink neon sign in script reading "SEE YOU IN LISBON", a velvet rope sagging across the front with a padlock hanging open, a black curtain at the back with a handwritten paper note pinned to it, glitter on the floor.
```
- **[X] srednji:** `the black curtain at the back, with the giant cardboard robot beside it`
- **[Y] blizu:** `the pink neon glow and the glitter in the air`

### 12. Gate C30 (zatvoren) · `bg_gate_c30` (Morgan; skrovište)
**SOBA:**
```
A closed departure gate at night with its lights off: rows of empty seats in the dark, the green glow of an emergency exit sign, a red sign "C30 CLOSED", strips of yellow-and-black tape, and a floor-to-ceiling window wall with a single airliner parked at the jet bridge under snow, runway lights beyond. The only light is the cold blue snow light from outside and the green exit sign.
```
- **[X] srednji:** `the floor by the window wall next to the closed jet bridge door`
- **[Y] blizu:** `the window glass, falling snow lit by the landing lights`

## Aerodrom: jedan kadar

Za ove: Image 1 = referenca stila, prompt = **STIL + opis** (kamera je već u opisu).

### 13. Restrooms · `bg_restroom`
```
An airport restroom at night: a row of white sinks under one long mirror that reflects only the empty room, a hand dryer, pale tiled walls, a yellow wet-floor sign, clean, slightly harsh light. Medium shot at standing eye height, level camera, horizon about 42% down. No people. 16:9.
```

### 14. Florist · `bg_florist`
```
A flower kiosk in the winter garden of an airport atrium, under a glass dome with snow on it, at night: a kiosk with a red-and-white striped awning, metal buckets of flowers (sunflowers, pink peonies, red roses, one bucket of black roses, tulips), a small till with a newspaper crossword on it, potted palms around, a stone fountain switched off for the night. Warm light. Medium shot at standing eye height, level camera, horizon about 42% down. No people. 16:9.
```

### 15. Newsstand · `bg_newsstand`
```
A newsstand called "Read & Go" next to the security exit of an airport at night: a wall of magazines, a wall of sweets and chocolate, a rack of paperbacks, neck pillows on hooks, a till. Bright shop light. Medium shot at standing eye height, level camera, horizon about 42% down. No people. 16:9.
```

### 16. Loading ekran: terminal · `bg_transit` (ista slika svaki put kad ideš negdje)
```
A long, plain, empty stretch of airport terminal at night: a moving walkway running straight away from the camera, a window wall along the left with snow falling over the apron and the runway lights, a row of ceiling lights, a hanging direction sign with simple arrows and no text. One-point perspective, calm and quiet, a little darker in the lower third (a caption goes there). Camera at standing eye height, level. No people. 16:9.
```

### 17. Naslovni ekran · `bg_title`
```
A dark airport window at night on New Year's Eve: an airliner at the gate in heavy snow, runway lights, and far away on the horizon the first fireworks over a city. The left third of the picture is calm and dark (the menu goes there). No people, no text. 16:9.
```

## Izvan aerodroma: 4 mjesta × 3 kadra

### 18. Avion AW 318 · `bg_plane_cabin`
**SOBA:**
```
The economy cabin of a narrow-body airliner at night during the flight, looking down the aisle: rows of seats three and three, only seat backs and headrests visible, dimmed blue cabin lighting with a few reading lights on, overhead bins closed, a green "EXIT" sign far down the aisle, small windows dark with snow streaking past.
```
- **[X] srednji:** `row 23 from the aisle: a window seat, a middle seat and an aisle seat`
- **[Y] blizu:** `the seat back and the small dark window beside it`

### 19. WC u avionu · `bg_plane_lavatory`
**SOBA:**
```
The inside of a narrow-body airliner's rear lavatory, seen from the open doorway: a tiny steel sink and counter, a mirror that reflects only the wall, a soap dispenser, a fold-down shelf, a small orchid in a vase, an "OCCUPIED" light, cool white light. Very cramped.
```
- **[X] srednji:** `the tiny sink and the mirror`
- **[Y] blizu:** `the light around the mirror and the brushed-steel wall`

### 20. Dolasci u Lisabonu · `bg_arrivals` (kraj igre, 01:31)
**SOBA:**
```
The arrivals hall of an airport in Lisbon at half past one in the morning: an escalator coming down into the hall, a metal barrier at its foot, a sign "CHEGADAS · ARRIVALS", a café with its shutter down, a cleaner's trolley, a few New Year's streamers on the floor, cool white light, almost empty.
```
- **[X] srednji:** `the foot of the escalator, by the metal barrier`
- **[Y] blizu:** `the escalator steps and their lights`

### 21. Klarin stan u Alfami · `bg_klara_flat` (tajni kraj; i za njen selfie u 21:50)
**SOBA:**
```
A small old flat in Alfama, Lisbon, at night on New Year's Eve: whitewashed walls, a wooden floor, a sofa with a knitted blanket, candles on every surface, a projector on a stool throwing a pale rectangle of light onto the living-room wall, a table with two champagne glasses and a bottle in an ice bucket, a tall window with wooden shutters open onto the floodlit wall of the church across the narrow street, blue azulejo tiles in the kitchen corner, a cat bed. Warm candlelight.
```
- **[X] srednji:** `the table with the two champagne glasses, the window behind it`
- **[Y] blizu:** `the open window with the floodlit church wall, candles in front of it`

## Za Nou: likovi uz ova 3 kadra

- **Cijela figura, stoji, prozirna pozadina, oko 3.000 px visine** (portret 9:16, 4K). Bliski kadar prikaže lik od
  prsa gore preko cijelog ekrana, pa manji sprite bude mutan. (Virginovi su 1.556 px: za blizu premalo.)
- **Kamera u visini očiju, ravno:** lik gleda otprilike u kameru, bez gledanja odozgo ili odozdo. Tada mu oči stoje
  na horizontu u svakom kadru.
- Igra sama poveća lik: širok 0,24 ×, srednji 0,5 ×, blizu 1 × (podesit ćemo kad stignu prvi likovi).

## Gotove slike (19. 12. 2026, Seedream 5.5)

| Datoteka | Kadar | Higgsfield (master 2720 × 1536) |
|---|---|---|
| `bg_gate_b12.webp` | širok | `hf_20261219_143639_cec27dd3-b79d-4b96-b24a-cd66b806d735` |
| `bg_gate_b12_mid.webp` | srednji | izrez širokog 1,45 ×, sredina na 0,4 širine |
| `bg_gate_b12_close.webp` | blizu | `hf_20261219_143921_3092f1ac-efb8-48e4-afcb-f6d454c4d5c9` |
| `bg_terrace.webp` | širok | `hf_20261219_150843_29a8524c-5565-4e7d-9d83-a69da7c35b62` |
| `bg_terrace_mid.webp` | srednji | izrez širokog 1,45 ×, sredina na 0,5 širine |
| `bg_terrace_close.webp` | blizu | `hf_20261219_153358_8d9b6d60-ac21-4a13-8f80-726ce19f7307` |
| `bg_library.webp` | širok | `hf_20261219_150901_74aef4f2-eb48-4759-bc9e-961f8cdd0b9f` |
| `bg_library_mid.webp` | srednji | izrez širokog 1,45 ×, sredina na 0,5 širine |
| `bg_library_close.webp` | blizu | `hf_20261219_153415_7b86253a-6954-40e0-beb4-6b108536b470` |
| `bg_cafe.webp` | širok | `hf_20261219_150905_7162a0e3-c68f-4677-965d-6bbac78c9307` |
| `bg_cafe_mid.webp` | srednji | izrez širokog 1,45 ×, sredina na 0,5 širine |
| `bg_cafe_close.webp` | blizu | `hf_20261219_152541_f4b4beb1-660d-43c5-8d46-30c727815ace` |
| `bg_duty_free.webp` | širok | `hf_20261219_150929_ff0aff14-5df7-4179-b86d-256d270bbe44` |
| `bg_duty_free_mid.webp` | srednji | izrez širokog 1,45 ×, sredina na 0,5 širine |
| `bg_duty_free_close.webp` | blizu | `hf_20261219_153429_0d8ae6ad-4ab9-4cc2-9326-733ef096cfff` |
| `bg_food_court.webp` | širok | `hf_20261219_150934_7d983294-36ac-431d-8cdb-44b02a86e786` |
| `bg_food_court_mid.webp` | srednji | izrez širokog 1,45 ×, sredina na 0,45 širine |
| `bg_food_court_close.webp` | blizu | `hf_20261219_152752_10e9aa9b-3d3d-42ca-b72e-254943bd4050` |
| `bg_bar.webp` | širok | `hf_20261219_151240_3b9fc5c3-65cc-4146-8744-2ae4c4bfe120` |
| `bg_bar_mid.webp` | srednji | izrez širokog 1,45 ×, sredina na 0,35 širine |
| `bg_bar_close.webp` | blizu | `hf_20261219_152613_7d89245d-efe8-45c7-b323-c4389d557ae5` |
| `bg_lounge.webp` | širok | `hf_20261219_151421_8f4960b4-88ae-43e5-8d0e-f4028244f931` |
| `bg_lounge_mid.webp` | srednji | izrez širokog 1,45 ×, sredina na 0,65 širine |
| `bg_lounge_close.webp` | blizu | `hf_20261219_152852_3c7cc9be-492e-4651-aa6c-c72d0c26a35a` |
| `bg_lounge_cellar.webp` | širok | `hf_20261219_151054_9cf6353e-8243-4624-b78b-ea05208363bd` |
| `bg_lounge_cellar_mid.webp` | srednji | izrez širokog 1,45 ×, sredina na 0,5 širine |
| `bg_lounge_cellar_close.webp` | blizu | `hf_20261219_153017_0e21150e-3692-4f6e-986f-ae860ea10c2d` |
| `bg_skyline.webp` | širok | `hf_20261219_151058_66fb34fd-32e2-4d43-b2ef-159347d7288e` |
| `bg_skyline_mid.webp` | srednji | izrez širokog 1,45 ×, sredina na 0,5 širine |
| `bg_skyline_close.webp` | blizu | `hf_20261219_153032_11baedf0-be91-4c5d-96b2-2f862a4f5523` |
| `bg_popcon.webp` | širok | `hf_20261219_151425_a48b243c-6ecf-48d1-8e08-84a7d69d7e76` |
| `bg_popcon_mid.webp` | srednji | izrez širokog 1,45 ×, sredina na 0,5 širine |
| `bg_popcon_close.webp` | blizu | `hf_20261219_152811_1579ac7f-ed30-4d84-ac4a-fb26d32cb3bd` |
| `bg_gate_c30.webp` | širok | `hf_20261219_151248_0020dda8-0b15-43cd-bcdb-9ead639ae97a` |
| `bg_gate_c30_mid.webp` | srednji | izrez širokog 1,45 ×, sredina na 0,5 širine |
| `bg_gate_c30_close.webp` | blizu | `hf_20261219_153001_aaea945e-9b1d-4ba6-b4ac-7a5565040e03` |
| `bg_restroom.webp` | jedan | `hf_20261219_151438_a2ca768f-c7b5-4407-abeb-682c42be2644` |
| `bg_florist.webp` | jedan | `hf_20261219_151442_14fd70d8-c995-4d7f-9ee7-097f87587493` |
| `bg_newsstand.webp` | jedan | `hf_20261219_151608_aa89d404-f1ea-4a69-8821-8f85d2226d42` |
| `bg_transit.webp` | jedan | `hf_20261219_143930_683cb571-2271-482d-b997-f59355378aba` |
| `bg_title.webp` | jedan | `hf_20261219_151612_992d9e95-6081-4004-807e-00944ae959dd` |
| `bg_plane_cabin.webp` | širok | `hf_20261219_151617_d0cf2444-6e8c-4225-a8b4-38700692046f` |
| `bg_plane_cabin_mid.webp` | srednji | izrez širokog 1,45 ×, sredina na 0,5 širine |
| `bg_plane_cabin_close.webp` | blizu | `hf_20261219_153337_3066a11b-4991-440b-939b-2498dabacbe6` |
| `bg_plane_lavatory.webp` | širok | `hf_20261219_151621_26d612c3-b99b-4f89-8e72-6314f8a677d3` |
| `bg_plane_lavatory_mid.webp` | srednji | izrez širokog 1,45 ×, sredina na 0,5 širine |
| `bg_plane_lavatory_close.webp` | blizu | `hf_20261219_153211_88b0dd23-a52c-4713-90ec-89003bce9a30` |
| `bg_arrivals.webp` | širok | `hf_20261219_151725_f6fc34ad-90be-475e-b4d1-cf04d77623ea` |
| `bg_arrivals_mid.webp` | srednji | izrez širokog 1,45 ×, sredina na 0,5 širine |
| `bg_arrivals_close.webp` | blizu | `hf_20261219_153156_b42e0572-8253-46e3-9b0b-20ad661f799c` |
| `bg_klara_flat.webp` | širok | `hf_20261219_151729_8d92065c-705f-463f-a869-169c364e14c1` |
| `bg_klara_flat_mid.webp` | srednji | izrez širokog 1,45 ×, sredina na 0,45 širine |
| `bg_klara_flat_close.webp` | blizu | `hf_20261219_153139_00cd993b-7afa-4163-b357-d47374e1c456` |
