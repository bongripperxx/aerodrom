# Layover

**An 18+ visual novel.** Adults only: sexual content, cheating, strong language. Every character in a sexual role
is an adult and says so on screen (Kiki 25, Morgan 27, Klara 28, Simone 29, Ema 41).

> 31 December, 17:40, gate B12. [Luka] (29, renameable) sells scheduling software to dentists and is flying to
> Lisbon to see Klara, his girlfriend of four years, for New Year's. She moved there fourteen months ago. He has been
> cheating on her for about thirteen of them. Then flight AW 318 is delayed to 23:40, and he has six hours in an
> airport with three women who are all waiting for the same plane, and Ema, 41, who designed the airport's new
> lounge and still has the key card.

Version 0.4: the whole story plays from the gate to ten endings, with no character art yet. All 53 backgrounds are
real art (Seedream 5.5 on Higgsfield, 19 Dec 2026).
New in 0.4: the live phone (texts while you talk, wrong chats, Klara's notes) and money, shops and gifts.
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
| Florist, Newsstand | Shop kiosks: buy something (the florist closes at 22:00) |

The timetables are `SCHEDULES` in `game/systems/state.rpy`; the texts are in `game/story/phone.rpy`. The map
shows who is where right now (♥: something can happen), and the last text from each woman, bottom middle.

Going anywhere costs 3 minutes, over a short loading screen of plain terminal (`bg_transit`, the same picture
every time). A meeting takes 15, a kiss 25, sex 30, a chat 10. All three women fit in one evening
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
- **Security's round** (`game/systems/guard.rpy`). One guard walks the terminal all evening, twenty minutes a
  stop. The map shows where he is (🔦) and where he goes next. If his round reaches a hiding spot while you're in
  there with her, his torch finds the curtain and you choose: hide (each spot has one place that works, and she
  texts you which along with the time; Ema tells you hers herself), talk your way out (only if he's never seen you
  before), or hold out a €10 note. Hidden: she likes you a little more (♥). Caught: fifteen minutes of his
  notebook. Caught three times: he reports you, and every hiding spot you haven't been to yet is locked for the
  night. They'll still see you on the plane. No new backgrounds: it all plays in the hiding spot's own.
- **Each woman reacts to Klara differently.** Morgan can tell when you lie and likes being asked. Kiki gets hurt by
  lies, but is the one who rewards you for one at first. Simone doesn't care, and likes that you won't fall in
  love with her.
- **Klara's suspicion** goes up when you ignore her, lie badly, send a selfie from the wrong place, or show up on
  Kiki's stream (Klara's sister watches it). Evidence on you in a selfie or at the arrivals hug counts too.
  4 or more and she knows by the time you land.
- **Missing the plane.** If her last scene would run past 23:20, she warns you. Stay anyway, and you spend
  midnight at the airport with her.

## The phone

There is one phone, and it always looks the same (`game/systems/handset.rpy`, drawn by `tools/make_ui.py` into
`game/gui/handset/`): the same handset in the same place on the left, with whatever scene you're in behind it out
of focus, so it works over every background, the map included. Only what's on its screen changes: Klara's chat in
the story, a live text, the inbox, Notes, the flight plan. The status bar shows the game's clock, a battery that
runs down through the night and the airport's (or the plane's) Wi-Fi.

- **In the story** a line said by `phone` (`{b}Klara ❤{/b}`, then the text) opens the phone and adds the message to
  her chat; `{b}You{/b}` sends one from you. While it's open your thoughts (`th`) and the choices sit to the right
  of it, and it's put away by itself as soon as someone in the room speaks, or when you open the map or leave.
- **A live text** first comes in as a notification on the right with its timer; click it to open the phone on that
  chat, answer from the reply chips, and put it away again. The timer keeps running while it's away.
- **The inbox** (the phone on the map) lists everyone who has texted you tonight; **the flight phone** has a tab for
  each woman's chat and one for the plan.

## The live phone

While you're out on the concourse, or in the middle of talking to one of them, Klara and the women who have your
number text you, live (`game/systems/livephone.rpy`, the texts in `game/story/texts.rpy`). A text slides in on the
right with a bar that runs down for about twenty seconds, and the game doesn't stop for it: keep reading her, or
answer. Ignored, a woman cools a little (♡ −1); Klara notices every second one you leave on seen.

- **Wrong chat.** Sometimes two arrive at once (Klara and Kiki, Klara and Morgan, Klara and Simone, Kiki and
  Morgan). The newest one opens on top, and every suggested reply is on the keyboard, so it's easy to send Klara's
  "Love you more, see you at arrivals" to Kiki, or Simone's line to Klara. Then you have twenty seconds to talk
  your way out of it. The dot on each reply is the colour of the chat it was meant for.
- **Notes.** What you tell Klara (what you ate, who you've been talking to, what that laugh on the call was,
  whether your phone is dying) goes in Notes, on the phone and on the map. Later she asks again; a different
  answer costs suspicion. Telling her your battery is dying buys you an hour of silence for free, and then she
  wonders why you're so online.
- **Texting in front of her.** Morgan and Simone notice when you answer your phone in the middle of talking to them
  (♡ −1, once a visit). Kiki doesn't: she's on hers.
- **Preferences > Phone > No rush** stops the bar: a text waits until you answer it. There are no video calls to
  play; Klara's calls stay as they were.

## Money, shops and gifts

Nothing in the airport is lying around for free: everything you give anyone tonight, you buy
(`game/systems/shops.rpy`, `game/story/gifts.rpy`). You start with €48 and the airline's €12 meal voucher. The airline's €40 voucher (at the gate desk
from 20:20), Gaz, Mira, Ivo, Kiki's stream and Simone pay you more as the night goes on; coffee, ramen and beer
cost money too. Three shops: **Duty Free** (its own place), the **florist** in the winter garden (closes at ten)
and the **newsstand** by security, both on the map as small kiosks with a picture each (`bg_florist`, `bg_newsstand`).

Each woman likes different things (`TASTES`): a gift is worth ♥ to ♥♥♥, or ♡ −1 if it's not her (red roses for
Simone, sunflowers for Morgan, whisky for Kiki), one gift each time you get closer to her. Her favourite (a black
rose for Morgan, a tiny axolotl for Kiki, airport slippers for Simone, peonies for Ema) opens a short extra
scene and comes back later: in her hiding spot, on the plane. Klara gets the sunflowers or the silk scarf at
arrivals, which helps, unless she already suspects something. It's extra content, not a route of its own: a gift
is worth about one good answer.

## The plane: a plan on the phone

The Mile High Club isn't a menu any more. After midnight, everyone who's up for it (she slept with you, or you
kissed and she likes you enough) texts you on her own: which lavatory, and what she won't do. Rui's announcement
stays pinned beside the chats: seatbelt sign off at 00:10, the drinks trolley in the aisle 00:25-00:50, supper in
business class at 00:30, wifi (and Klara) at 01:15, seatbelt sign for landing at 01:45. You answer each of them
with a time (00:10, 00:30, 00:50, 01:15, 01:30) or "not tonight", change your mind as often as you like, and put
the phone away (`game/systems/flightplan.rpy`, `game/story/flight.rpy`).

Then the flight plays out the way you planned it. Nobody gets past the trolley at 00:30. Simone has her supper
first, Kiki is asleep by one, Morgan won't come straight from somebody else and Kiki won't come straight from
Simone (they'd smell it). Two at the same time and you pick one at the door. In a lavatory at 01:15, you read
Klara's message late. A time that goes wrong (trolley, queue, supper, two at once) gets one more try: she texts
and you pick a later time. Asleep, or the wrong smell, and she's done for the flight. Only one plan gets all three
with nothing going wrong: Morgan 00:10, Kiki 00:50, Simone 01:30.

## Endings (10, one secret)

| Ending | How |
|---|---|
| Mile High Club ★ Triple Crown | All three up for it on the plane, and a plan that gets you to all three |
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
**Preferences > Phone > No rush** stops the live texts' timer.

## The parts of the project

| Where | What |
|---|---|
| `game/script.rpy` | The 18+ gate, the start, the loop (Klara → map → place), the gate, the places when nobody's there |
| `game/systems/state.rpy` | The clock, where each woman is (`SCHEDULES`), her scenes (`SCENES`) and hiding spots, the map's places (`PLACES`), points, mistakes, suspicion, evidence, endings |
| `game/systems/ui.rpy` | The map, the clock, event-picture cards, profile cards, the endings list, the end card |
| `game/systems/characters.rpy` | Who speaks and in what colour: Morgan violet, Kiki pink, Simone caramel, Ema rose, Klara teal, you gold |
| `game/systems/audio.rpy` | Each woman's theme, each place's ambience (placeholders from Passport Virgin) |
| `game/story/intro.rpy` | 17:38 at gate B12 |
| `game/story/ema.rpy` | Ema, the bait in the closed Skyline Lounge, and her second chance after nine |
| `game/story/morgan.rpy`, `kiki.rpy`, `simone.rpy` | Her three scenes, her chats, her "stay" ending |
| `game/story/phone.rpy` | The women's texts: where they've gone, invitations, rendezvous, second chances, and the inbox |
| `game/systems/handset.rpy` | The one phone: the handset, the scene blurred behind it, its chats, the story's texts, the live notification and open phone |
| `game/systems/livephone.rpy` | The live phone: texts that arrive during scenes, the timer, wrong chats, Notes |
| `game/story/texts.rpy` | What they text live, the wrong-chat comebacks, and what Notes says |
| `game/systems/shops.rpy` | Money, the items, the three shops, the shop screen, who likes what (`TASTES`) |
| `game/story/gifts.rpy` | Giving gifts, each woman's reactions, the four favourite-gift scenes, Klara's at arrivals |
| `game/story/klara.rpy` | Klara's messages and calls, the extra ones if you ignored her, her calls mid-scene |
| `game/systems/flightplan.rpy` | The flight's rules, the plan's simulator, the flight phone screen |
| `game/story/flight.rpy` | What they text on the plane, the flight slot by slot, mishaps and second tries, Klara's wifi message |
| `game/story/endings.rpy` | The plane, the three lavatory scenes, arrivals, every ending |
| `game/tests/tests.rpy` | Automated playthroughs (not shipped) |
| `game/systems/shots.rpy` | The three shots of a place (wide, mid, close), `shot()` and the `in_shot` sprite position |
| `tools/make_backgrounds.py` | Draws the map's floor plan, and placeholder backgrounds only with `--force` (needs Pillow) |
| `tools/convert_backgrounds.py` | Turns Higgsfield masters into the game's backgrounds and mid shots (needs Pillow) |
| `tools/make_ui.py` | Draws the dialogue box, buttons and frames (Passport Virgin's, recoloured to champagne gold) and the phone (`game/gui/handset/`) |
| `docs/character-prompts.md` | Prompts for drawing the characters |
| `art/backgrounds.md` | Prompts for every background (Higgsfield), in three shots, and the rules they follow |

## Art

There is no character art yet. The women are voices with a profile card the first time you learn their name, and
every intimate moment is an **event picture** card that describes what the picture will show. Sprites go in
`game/images/char/` as `<who>_<outfit>_<expression>.webp` and are picked up automatically, as in Passport Virgin.

**Backgrounds** are done: 53 pictures in `game/images/bg/`, made on Higgsfield with Seedream 5.5 (prompts, method and
the master file of each in `art/backgrounds.md`). `tools/convert_backgrounds.py` turns a folder of 2720 x 1536
masters into the game's 1920 x 1080 WebP files and cuts each mid shot out of its wide shot.

**Three shots of each place** (`game/systems/shots.rpy`): every place where someone can stand with you has a wide
shot (`bg_<place>`, when you arrive), a mid shot (`bg_<place>_mid`, when you talk to her: `woman()` cuts to it) and
a close shot (`bg_<place>_close`, background out of focus, for the close moments). All three are drawn from standing
eye height with a level camera, so the horizon sits at the same height (`EYE_LINE`); a sprite shown `at in_shot(x)`
keeps her eyes on it and only changes size, so a cut between shots reads as the camera moving in. The mid shot is
the wide picture cropped 1.45x around the eye line; the close shot is its own picture, softened a little more in the
game (`SHOT_CLOSE_BLUR`). If a mid or close picture is missing, the wide one stands in, zoomed (and blurred for
close). Restrooms, the kiosks, the loading screen and the title have one picture each.

## Tests

`tools/run_tests.sh` plays the game on a throwaway copy (your saves are never touched): `perfect` goes wherever one of
them is ready (as her texts say), with every first answer, and checks that it reaches the Triple Crown, `ignore_klara` ignores her call in
the Skyline Lounge and every one after, `secret` checks the secret ending, `ema_later` plays the Skyline Lounge after nine, `together` plays the three shared scenes and a missed rendezvous, `shops` buys at the kiosks and gives each woman
her favourite, `live_phone` clicks through the real phone panel (a wrong chat, then a story that doesn't match
Notes), `flight` plays three plans that go wrong (two at once, supper, a second try; Kiki asleep; Morgan smelling
Simone), `flight_phone` clicks through the flight phone, `random_1` to `random_4` wander at random to an ending (shopping, gifting and answering texts at random), `shots` cuts between the three shots with a stand-in sprite, `phone_story` checks that the phone opens on a text, keeps your thoughts and choices beside it and is put away when someone speaks, `screens`, `map_screen`, `live_phone`, `flight_phone`, `shots` and `phone_story` take screenshots into `tests/screenshots/`. On Linux without a
screen it uses `xvfb-run`.
