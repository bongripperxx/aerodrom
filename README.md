# Layover

**An 18+ visual novel.** Adults only: sexual content, cheating, strong language. Every character in a sexual role
is an adult and says so on screen (Kiki 25, Morgan 27, Klara 28, Simone 29, Ema 41).

> 31 December, 17:40, gate B12. [Luka] (29, renameable) sells scheduling software to dentists and is flying to
> Lisbon to see Klara, his girlfriend of four years, for New Year's. She moved there fourteen months ago. He has been
> cheating on her for about thirteen of them. Then flight AW 318 is delayed to 23:40, and he has six hours in an
> airport with three women who are all waiting for the same plane, and Ema, 41, who designed the airport's new
> lounge and still has the key card.

Version 0.2: the whole story plays from the gate to ten endings, with placeholder pictures and no character art.
Everything happens inside the terminal (the sex scenes are hiding spots), except the plane and the secret ending.

## The game in one breath

A map of the terminal and a clock. Every place you go and everything you do costs minutes; boarding starts at
23:00 and the gate closes at 23:20. Nobody stays put: Morgan, Kiki and Simone wander the terminal all evening
(each has her own timetable), so the story is wherever you go. Each has three scenes: meet her wherever you find
her, kiss her at her place, then sex at her hiding spot at the time she texts you. Once you've met them they text
you: where they've gone, when something can happen, and the time and place of the rendezvous (miss it and she
gives you one more chance, then she's gone). Klara texts and calls about every half hour too, and whatever is
still on you (lipstick, glitter, perfume) is what she sees.

**The bait.** Ten minutes in, Ema sits down next to you with two cups of airport wine and takes you behind the
hoarding into the Skyline Lounge, finished but not open until March. Just as it's about to happen, Klara calls. Answer, and the moment's gone (Ema says come back
after nine). Ignore it, and it happens, and Klara doesn't forget: she calls more often, she calls in the middle of
your later scenes, and at arrivals she knows where your phone was at six.

The **Mile High Club** on the plane is the main ending; the Triple Crown (all three) is the perfect run.

## The map

A fictional Terminal 2, drawn like a real airside map: a round central atrium with a winter garden under the
dome (café, food court, Duty Free, with the bar and restrooms in the east wing and the library in the quiet west
wing), pier B out to the north-west with gate B12 and the smokers' roof terrace, pier C to the south-east (closed
for the night: the Pop Con booth and gate C30), the lounges on level 2 up the escalator, security below, and the
apron, taxiways and runway outside. Klara and the phone sit in the right-hand column.

| Place | Who, and when |
|---|---|
| Gate B12 | Home base: wait, call Klara, read your texts, board. Everyone ends up here before boarding. |
| Library | Morgan reads here (early, and again later) |
| Smokers' terrace | **Morgan**: the kiss, whenever she's out here from 19:00 (she texts you the weather) |
| Gate C30 (closed wing) | **Morgan**: sex, at the time she texts you (unlocked by the kiss) |
| Food court | Kiki at the claw machine at the start; Morgan and Kiki drift back here to eat |
| Café Bean There | **Kiki**: live on stream, then the kiss, whenever she's streaming here from 19:00 |
| Pop Con booth (closed) | **Kiki**: sex behind the cosplay curtain, at the time she texts you |
| Runway Bar | Simone at the start and later; Kiki and the stag party late on |
| Duty Free | **Simone**: perfume, then the kiss, whenever she's shopping here from 19:00 |
| Aurora Lounge | **Simone**: sex in the champagne store, at the time she texts you (her guest pass gets you in) |
| Skyline Lounge (closed) | **Ema**: after nine, if it didn't happen at six |
| Restrooms | Wash off the evidence (10 min) |

The timetables are `SCHEDULES` in `game/systems/state.rpy`; the texts are in `game/story/phone.rpy`. The map
shows who is where right now (♥: something can happen), and the last text from each woman, bottom middle.

Walking costs 5 minutes. A meeting takes 15, a kiss 25, sex 30, a chat 10. All three women fit in one evening
only if you plan it, and only if you don't spend too long on the phone with Klara.

## Rules of the routes

- **The flirt meter.** There's a choice every two or three lines, and no answer is simply right or wrong:
  each one adds 0 to 3 hearts to her meter (♥ to ♥♥♥), by how well it suits *her*. A few answers that really
  don't suit her take one off (♡ −1). Morgan wants honesty, real questions and no fast flirting; Kiki wants you
  to be a dork with her and mean it; Simone wants bold, clear answers; Ema wants you to flirt openly. She kisses
  you at `KISS_NEED` and lets you into her hiding spot at `SEX_NEED` (both in `state.rpy`); until then she
  texts that she's not sure yet, and chatting with her between scenes tops the meter up. Ema's meter decides
  whether she sleeps with you at nine (`EMA_NEED`). The map shows her meter as six hearts in the right column.
  A real mistake (telling Morgan to smile, telling Kiki to tone it down, ...) is still a mistake: two and
  she's done with you. `(good=True)` marks the answer she likes best; the automated tests pick it.
- **Two in one place.** The first time two of them share a place (Kiki and Simone in Duty Free early, Morgan and
  Kiki at the food court around eight, Morgan and Simone in Duty Free around half nine), they talk to each other
  and then to you (`game/story/together.rpy`). After that you pick one; the one who's ready for you comes first.
- **Standing her up.** She waits 70 minutes at her hiding spot. Miss it and she says so the next time you see her,
  and texts one more time; miss that too and she's done with you for the night.
- **Each woman reacts to Klara differently.** Morgan can tell when you lie and likes being asked. Kiki gets hurt by
  lies, but is the one who rewards you for one at first. Simone doesn't care, and likes that you won't fall in
  love with her.
- **Klara's suspicion** goes up when you ignore her, lie badly, send a selfie from the wrong place, or show up on
  Kiki's stream (Klara's sister watches it). Evidence on you at a video call or at the arrivals hug counts too.
  4 or more and she knows by the time you land.
- **Missing the plane.** If her last scene would run past 23:20, she warns you. Stay anyway, and you spend
  midnight at the airport with her.

## Endings (10, one secret)

| Ending | How |
|---|---|
| Mile High Club ★ Triple Crown | Sex with all three before boarding, then all three on the plane |
| Mile High Club | The lavatory at midnight with one of them |
| Midnight at Gate C30 / Behind the Curtain / After Hours | Miss the flight to stay with Morgan / Kiki / Simone |
| Caught at Arrivals | Klara's suspicion reaches 4 |
| Got Away With It | Sex with someone, Klara never finds out (your phone buzzes in the taxi) |
| Clean Break | Tell Klara the truth (on the plane, or at midnight if you stayed) |
| Secret: Home for New Year | No sex with anyone at the airport (Ema included), say nothing: Klara's flat in Alfama |
| Stranded | Miss the plane alone |

The main menu's **Endings** lists the ones you've reached.

## Playing it

It's a Ren'Py 8.6.2 project, 1920 x 1080, like Passport Virgin. With the SDK in `../renpy-8.6.2-sdk`:

```bash
../renpy-8.6.2-sdk/renpy.sh .            # play
../renpy-8.6.2-sdk/renpy.sh . lint       # check the scripts
tools/run_tests.sh                       # automated playthroughs (see below)
```

Or open the Ren'Py launcher, set the projects folder to `program/`, and pick Layover.

**Preferences > Story** has two switches: *Stage directions* (italic notes that say what happens while there are no
character pictures) and *Route points* (a small note for each point, mistake and change in Klara's mood).

## The parts of the project

| Where | What |
|---|---|
| `game/script.rpy` | The 18+ gate, the start, the loop (Klara → map → place), the gate, the places when nobody's there |
| `game/systems/state.rpy` | The clock, where each woman is (`SCHEDULES`), her scenes (`SCENES`) and hiding spots, the map's places (`PLACES`), points, mistakes, suspicion, evidence, endings |
| `game/systems/ui.rpy` | The map, the clock, the phone box, event-picture cards, profile cards, the endings list, the end card |
| `game/systems/characters.rpy` | Who speaks and in what colour: Morgan violet, Kiki pink, Simone caramel, Ema rose, Klara teal, you gold |
| `game/systems/audio.rpy` | Each woman's theme, each place's ambience (placeholders from Passport Virgin) |
| `game/story/intro.rpy` | 17:38 at gate B12 |
| `game/story/ema.rpy` | Ema, the bait in the closed Skyline Lounge, and her second chance after nine |
| `game/story/morgan.rpy`, `kiki.rpy`, `simone.rpy` | Her three scenes, her chats, her "stay" ending |
| `game/story/phone.rpy` | The women's texts: where they've gone, invitations, rendezvous, second chances, and the inbox |
| `game/story/klara.rpy` | Klara's messages and calls, the extra ones if you ignored her, her calls mid-scene |
| `game/story/endings.rpy` | The plane, the Mile High Club, arrivals, every ending |
| `game/tests/tests.rpy` | Automated playthroughs (not shipped) |
| `tools/make_backgrounds.py` | Draws the placeholder backgrounds and the map's floor plan (needs Pillow) |
| `tools/make_ui.py` | Draws the dialogue box, buttons and frames (Passport Virgin's, recoloured to champagne gold) |
| `docs/character-prompts.md` | Prompts for drawing the characters |

## Art

There is no character art yet. The women are voices with a profile card the first time you learn their name, and
every intimate moment is an **event picture** card that describes what the picture will show. A picture saved as
`game/images/bg/bg_<place>.webp` replaces a placeholder background; sprites go in `game/images/char/` as
`<who>_<outfit>_<expression>.webp` and are picked up automatically, as in Passport Virgin.

## Tests

`tools/run_tests.sh` plays the game on a throwaway copy (your saves are never touched): `perfect` goes wherever one of
them is ready (as her texts say), with every first answer, and checks that it reaches the Triple Crown, `ignore_klara` ignores her call in
the Skyline Lounge and every one after, `secret` checks the secret ending, `ema_later` plays the Skyline Lounge after nine, `together` plays the three shared scenes and a missed rendezvous, `random_1` to `random_4` wander at
random to an ending, `screens` and `map_screen` take screenshots into `tests/screenshots/`. On Linux without a
screen it uses `xvfb-run`.
