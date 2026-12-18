## The plane, the Mile High Club, Lisbon arrivals, and the endings.

## Who's on the plane and up for the lavatory: everyone you slept with, and anyone you got as far as a kiss
## with who likes you enough (3 points). When and in what order is your plan (story/flight.rpy).
init python:
    def mile_candidates():
        return [w for w in WOMEN if not closed(w) and (store.stage[w] >= 3 or (store.stage[w] == 2 and store.points[w] >= SEX_NEED[w] - SEX_POINTS))]


default mile_count = 40

label plane:
    hide screen clock_hud
    hide screen live_phone
    $ live_clear()
    $ quick_menu = True
    scene bg_plane_cabin with fade
    $ play_place("plane")
    $ music_off(2.0)
    $ mo_on = stage["morgan"] >= 1 and not closed("morgan")
    $ ki_on = stage["kiki"] >= 1 and not closed("kiki")
    $ si_on = stage["simone"] >= 1 and not closed("simone")
    $ place_caption(_("AW 318 · Seat 23B"))
    sd "The cabin smells of de-icer and someone's egg sandwich. Seat 23B. A middle seat. Of course it's a middle seat."
    menu:
        "Accept your fate":
            th "Six hours of delay, and the universe still had notes."
        "Look for an empty row":
            sd "There is no empty row. There is never an empty row on New Year's Eve."
        "Ask the flight attendant about an upgrade":
            fa "Sir, eleven people have asked me that tonight. You're the first to say please. It's still no."
    if "sunflowers" in bag:
        sd "The sunflowers go in the overhead locker, between somebody's duty-free gin and a guitar case. Still yellow. Still for Klara."
    if mo_on and ki_on:
        sd "23A, the window, is Morgan, already reading, boots off. 23C, the aisle, is Kiki, with Señor Bubbles in a seatbelt extension."
        mo "Of course."
        ki "Of COURSE. Hi. Hello. This is fine. This is so normal."
        menu:
            "\"Ladies.\"":
                mo "Don't."
                ki "Hi!"
            "\"Does anyone want to swap?\"":
                ki "NO."
                mo "No."
            "Sit down very, very carefully":
                th "Like defusing something. Something with two wires, both of them looking at me."
        sd "He sits down between them. Nobody says anything for a long time. Kiki offers him a gummy bear. Morgan turns a page very loudly."
        menu:
            "Take the gummy bear":
                $ point("kiki", 1)
                ki "It's a red one. I saved the red ones. Don't make it weird."
            "Read over Morgan's shoulder":
                $ point("morgan", 1)
                mo "Chapter twenty-three. Don't. I'm about to find out if he bites her."
            "Close your eyes and pretend to sleep":
                th "Nobody believes me. I don't believe me."
        if "loved_gift_morgan" in flags and "loved_gift_kiki" in flags:
            sd "A black rose in Morgan's buttonhole. A tiny axolotl on Kiki's phone. Each of them looks at the other one's present, and then at him."
            ki "...Did you buy her a flower?"
            mo "Did you buy her a keyring?"
            th "I did both of those things. I'd like the plane to crash now, very gently, just this row."
        th "Two and a half hours. Two and a half hours in the middle."
    elif mo_on:
        sd "23A, the window, is Morgan, already reading, boots off."
        mo "Of course. Of course it's you."
    elif ki_on:
        sd "23C, the aisle, is Kiki, whispering into her phone. She sees him and her whole face goes pink."
        ki "Chat. Chat. You will not believe who's in 23B."
        if "loved_gift_kiki" in flags:
            sd "She holds the phone up so the axolotl on it can see him too."
            ki "Say hi to [axolotl_name]. He's been worried about you."
    if si_on:
        sd "Up front, through the gap in the business-class curtain: a camel coat being hung up by a flight attendant who looks slightly afraid of it."
        if "loved_gift_simone" in flags:
            sd "Under the camel coat, on the business-class footrest: a pair of grey airport slippers. Nobody is to mention them."
    if "gaz_scarf" in flags:
        sd "Row 30: Gaz, asleep with his mouth open, wearing a scarf that used to be his. Somebody has written TASH 4EVA on his arm in eyeliner."
    if "ema_met" in flags:
        sd "Row 2, on the other side of the curtain, a cream trench coat. Ema catches his eye as he passes, raises a plastic cup of cava an inch, and goes back to her crossword."
    $ clock = DEPARTURE
    sd "At 23:41 the engines go up, the snow streams sideways past the window, and the airport falls away underneath them, a long glass box full of light."
    menu:
        "Watch the airport fall away":
            th "Six hours in that box. From up here it looks like a lantern somebody left on."
        "Close your eyes for take-off":
            th "I always close my eyes for take-off. Klara thinks it's sweet. It's cowardice."

    captain "Good evening from the flight deck. Sorry for the wait, folks. We'll be at cruising altitude over Belgium in about twenty minutes, which means midnight happens up here with us. The crew will be round with something fizzy."
    $ clock = 24 * 60
    sd "Midnight. The whole cabin counts down out loud, badly, from ten. Somebody's baby cries on 'one'. Rui, the flight attendant, pops a bottle of cava in the galley and everyone cheers."
    menu:
        "Count down with everyone":
            th "I get to 'four' before I notice I'm doing it with my whole chest."
        "Toast the window":
            th "Happy New Year, Belgium. Or France. Or whatever that is, down there in the dark."
        "Think about Klara's question":
            th "Midnight. Somewhere down there she's holding a glass, and a question, and nobody to ask."
    fa "Feliz Ano Novo, everyone. Happy New Year. Please remain seated, unless it's an emergency."

    $ cands = mile_candidates()
    if cands:
        ## Each of them texts you on her own; you plan the night on the phone (story/flight.rpy).
        call mile_plan(cands)
    else:
        th "Midnight at thirty-five thousand feet, with a plastic cup of cava, between a stranger and the aisle."
        th "Happy New Year, [player_name]."
        call flight_klara
    jump arrivals


label mile_morgan:
    sd "Morgan closes her book on her finger, unbuckles, and steps over his knees to the aisle without a word. Her coat brushes his face. She smells of cloves and cold air."
    menu:
        "Count to sixty, the way she'd want":
            $ mile_count = 40
            sd "He counts to sixty, very slowly. At forty he gives up and follows."
        "Count to sixty. All the way":
            $ mile_count = 60
            sd "Fifty-eight. Fifty-nine. Sixty. He gets up like a man leaving a dentist's waiting room."
        "Don't count. Go":
            $ mile_count = 10
            sd "He makes it to ten, and that's being generous."
    scene bg_plane_lavatory with dissolve
    sd "The rear lavatory. The door is unlocked. She's inside, leaning against the tiny sink with her arms folded, like she's been waiting for a bus."
    if mile_count == 40:
        mo "You counted to forty. I heard you get up. It's an impatient number. I like it."
    elif mile_count == 60:
        mo "Sixty. You actually counted to sixty. I was about to come back and get you. Never do that again."
    else:
        mo "Ten seconds. Rui saw you. Rui sees everything. {dir}(she almost smiles){/dir} I'd have lasted eight."
    sd "The lock clicks. The sign outside flips to OCCUPIED. There is no room. There is barely room for one person and her opinions."
    mo "Thirty-five thousand feet. On the first night of a year I didn't want. Say it."
    menu:
        "\"Yes. I want you. Here.\"" (good=True):
            mo "Good. Me too. Stop if I say stop."
        "\"I've wanted you since you said 'Don't.' Yes.\"":
            mo "{dir}(a breath, nearly a laugh){/dir} Since gate B12. Good. Me too. Stop if I say stop."
        "\"I want you. And it's a better year already.\"":
            mo "Don't be sweet. I'll have to kill you. Me too. Stop if I say stop."
    cg "A space the size of a wardrobe. Her back against the tiny mirror, his hands braced on the walls, both of them trying very hard not to laugh at the vacuum flush going off next door."
    menu:
        "Kiss her, to stop the laughing":
            mo "{dir}(against his mouth){/dir} That's cheating."
        "Laugh with her":
            mo "Stop it. If I start, I won't stop, and they'll have to land the plane."
        "Hold her face until she's still":
            sd "She goes still. She looks at him like a book she's decided to finish tonight."
    cg "She takes her rings off again, one by one, and this time drops them into his trouser pocket. \"Same deal. Hold these.\" Her hands, bare and cold, under his shirt."
    cg "Turbulence. She grabs his shirt, and then doesn't let go of it, and the plane drops a hundred feet and neither of them notices."
    menu:
        "Hold on to her":
            th "The plane drops. I don't let go. Neither does she."
        "\"Is that us or the plane?\"":
            mo "Both. Shut up."
        "Brace a hand on the ceiling":
            sd "His palm flat on the ceiling, her laugh in his throat."
    cg "Her forehead against his. Her eyes open the whole time. \"Happy New Year,\" she says, very quietly, into the space between them, like a secret she's decided to tell only once."
    menu:
        "\"Happy New Year, Morgan.\"":
            mo "Don't make it a thing."
            sd "She's smiling. It's a thing."
        "Say nothing. Keep looking at her":
            th "She doesn't look away. I don't either. That's all of it."
    sd "Somebody knocks. Rui."
    fa "Everything all right in there?"
    menu:
        "Let Morgan answer":
            mo "{dir}(perfectly calm){/dir} Fine. Air sickness. Very sick. Both of us."
        "\"Just a minute!\"":
            mo "{dir}(a hand over his mouth, perfectly calm){/dir} Air sickness. Very sick. Both of us."
    fa "{dir}(a long pause){/dir} Of course, madam. There are bags in the seat pocket. For the sickness."
    $ set_stage("morgan", 3)
    $ mark("lipstick")
    scene bg_plane_cabin with dissolve
    sd "Back in 23A, she opens her book. He catches her smiling at chapter twenty-three. She doesn't take her rings back until Lisbon."
    return

label mile_kiki:
    sd "Kiki's phone lights up the whole row. She types something, deletes it, types it again, and then turns to him with the face of someone about to jump off a high diving board."
    ki "{dir}(whispering){/dir} I'm going first. Count to a hundred. No. Fifty. Thirty. Just come."
    menu:
        "Count to thirty":
            th "Thirty. I count like a man defusing a bomb made of glitter."
        "Count to a hundred, just to tease her":
            sd "He gets to forty-one before his phone lights up: \"????????\""
        "Go now":
            sd "He's up before she's out of the row. She hisses \"thirty!\" over her shoulder, delighted."
    scene bg_plane_lavatory with dissolve
    sd "Rear lavatory. She's already inside when he knocks the knock they agreed: shave and a haircut. She insisted. She opens the door on 'two bits.'"
    if "pilot_tip" in flags:
        th "The rear ones are four centimetres bigger. The man at the bar was right. Four centimetres has never mattered so much."
    ki "Okay. Okay okay okay. We're doing this. I've never done this. Nobody on my whole stream has ever done this. I asked them once. They lied."
    menu:
        "\"They definitely lied.\"":
            ki "Right?? Nobody's done this. It's a myth. We're a myth."
        "\"Should we test the sink first?\"":
            ki "{dir}(wobbling it){/dir} It's... structurally emotional. It'll be fine."
        "Kiss her, to slow her down":
            ki "{dir}(muffled){/dir} ...okay. Okay. That helped."
    ki "Say yes."
    menu:
        "\"Yes.\"":
            ki "Say it properly."
            p "I want you, Kiki. Right here. At thirty-five thousand feet."
            ki "Oh no, that was so good. Okay. Pineapple's still the word."
        "\"I want you, Kiki. Right here. At thirty-five thousand feet.\"" (good=True):
            ki "Oh no, that was so good. You skipped the bit where I make you say it properly. Pineapple's still the word."
        "\"Yes. Is pineapple still the word?\"":
            ki "Pineapple's still the word. Now say the rest."
            p "I want you. Right here."
    cg "Her lilac hair flattened against the ceiling, Señor Bubbles nowhere, glitter everywhere. They laugh so hard at the tiny sink that they have to stop and start again."
    menu:
        "\"Where's Señor Bubbles?\"":
            ki "Safe. Seatbelt. Don't look at him, he's shy."
        "Try to stop laughing":
            th "I can't. She can't. We try twice."
        "Lift her up onto the counter":
            ki "Oh. Oh, okay, yes. Hi."
    cg "She sits up on the edge of the little steel counter, knees either side of him, and her trainers knock the soap dispenser off the wall. Neither of them picks it up."
    menu:
        "Leave the soap where it is":
            th "The soap lives on the floor now. It's earned it."
        "\"We're paying for that.\"":
            ki "Put it on my tab. I have a tab. I have an accountant."
    cg "Then they don't laugh. The engines are loud enough to cover anything. That turns out to be important. She buries her face in his shoulder, and the girl who narrates everything says nothing at all."
    menu:
        "Hold her":
            sd "He holds her. She holds on, like the plane might go without them."
        "\"Kiki.\"":
            ki "{dir}(muffled){/dir} Shh. Don't narrate. That's my job."
    sd "Somebody knocks. Rui."
    fa "Sir? Madam? It's been eleven minutes."
    ki "Eleven? Oh my god. Coming. I mean— we're coming out. Exiting. Bye."
    $ set_stage("kiki", 3)
    $ mark("glitter")
    scene bg_plane_cabin with dissolve
    sd "Back in his seat, his phone buzzes: a photo of the lavatory sign, OCCUPIED, with seventeen sparkle emojis and the words \"MILE HIGH CLUB 🛫💗 (do NOT tell chat)\"."
    return

label mile_simone:
    sd "A message, then nothing. Then the business-class curtain twitches, and a hand with gold rings and a perfect red nail beckons once, the way you call a waiter."
    menu:
        "Go, like a good waiter":
            th "I've been summoned. I go."
        "Wait thirty seconds, for dignity":
            th "Thirty seconds. I make it to twelve."
        "Finish your cava first":
            th "I finish it in one. Dignity is for people in business class."
    scene bg_plane_lavatory with dissolve
    sd "The forward lavatory, past the curtain, where a man in economy is not technically allowed to go. Rui looks at him. Rui looks at the curtain. Rui decides he didn't see anything."
    sd "Simone is inside with two glasses of business-class champagne. Real glass. She has, somehow, a third glass for no reason."
    si "Mine. I asked. They pour my house up here. I chose the wine list in May."
    menu:
        "\"What's the third glass for?\"":
            si "Later. Everything has a purpose. Even you."
        "Take a glass and toast her":
            si "To the party. I am the party. Drink."
        "\"Is this even legal?\"":
            si "Darling, nothing in business class is illegal. It's merely billed."
    si "Here's the brief. Seven minutes before someone needs this lavatory. I'd like to use all seven. In words."
    menu:
        "\"I want you. Here. Now.\"" (good=True):
            si "Good."
        "\"Seven minutes is plenty.\"":
            si "In words, darling. Not boasts."
            p "I want you. Here. Now."
            si "Good."
        "\"I want you. And I want all seven.\"":
            si "Good. Greedy. Good."
    cg "Her hand over his mouth. The business-class lavatory has a real orchid in a little vase. It doesn't survive."
    menu:
        "Apologise to the orchid":
            si "{dir}(muffled, then not){/dir} Shh. It had a good life."
        "Let her give the orders":
            si "Good. Listen to me."
    cg "Her heels on the sink, her curls brushing the ceiling, her voice in his ear giving instructions, very low and very clear. He follows every one."
    menu:
        "Follow every one":
            th "Every one. In order. I've never been so good at anything."
        "Make her lose her place":
            si "...Where was I. Don't. Don't stop. I'll remember."
    cg "The plane banks over the coast. Lisbon somewhere ahead, a city full of fireworks, a rooftop with three hundred guests and a cellist on stilts. She doesn't think about any of it. He can tell."
    sd "When she opens the door, she's perfect again. He is not."
    si "You were never here."
    menu:
        "\"I was never here.\"":
            si "Good boy."
        "\"Then whose earring is this?\"":
            sd "She takes it out of his hand without looking, and puts it back in."
            si "Nobody's. Neither are you."
    sd "She hands him the third glass on the way out."
    si "For the walk of shame. Economy's a long way back."
    $ set_stage("simone", 3)
    $ mark("perfume")
    scene bg_plane_cabin with dissolve
    return


label arrivals:
    scene bg_arrivals with fade
    $ play_place("arrivals")
    $ place_caption(_("Lisbon · Arrivals · 01:31 local time"))
    sd "Arrivals at half past one in the morning: a cleaner, a taxi driver asleep on his sign, and Klara at the bottom of the escalator in a yellow coat, holding a cardboard sign."
    sd "The sign says LIAR. With a heart."

    ## What's still on you counts at the hug.
    python:
        hug_evidence = sorted(evidence)
        hug_found = len(hug_evidence)
        suspicion += hug_found

    if "confessed" in flags:
        jump end_clean_break
    ## Whatever's left in the bag for her: sunflowers, the scarf (story/gifts.rpy).
    call klara_gifts
    if suspicion >= CAUGHT_AT:
        jump end_caught
    if sex_count() > 0:
        jump end_got_away
    ## Nobody at the airport (kisses don't count): the secret ending.
    jump end_secret_klara


label end_clean_break:
    sd "She's still there. He didn't think she would be."
    sd "The LIAR sign is face down on the floor. She has a sports bag at her feet: his things, from her flat. His toothbrush. The hoodie he left in August."
    kl "I wanted to hear it to my face. Since you finally managed to tell me."
    menu:
        "\"Klara—\"":
            kl "No. My turn."
        "\"I'm sorry.\"":
            kl "I know. You sounded sorry over three countries."
        "Say nothing. Let her talk":
            th "I owe her the silence. I owe her a lot more than that."
    kl "I was going to ask you to move here. That was the question at midnight. I had a key cut. It's in the bag, actually. You can keep it. It's a souvenir."
    kl "Thank you for telling me. Really. It's the first true thing you've given me in a year."
    menu:
        "Give her the key back":
            kl "{dir}(she takes it, and looks at it for a long time){/dir} ...Thank you."
        "Keep the key":
            kl "Keep it. Open something with it one day. Not me."
        "\"Can I call you, sometime?\"":
            kl "Sometime. Not this year."
    sd "She hugs him, very briefly, the way you hug someone at a funeral, and walks out into the Lisbon night in her yellow coat."
    $ best = max(WOMEN, key=lambda w: (stage[w], points[w]))
    if stage[best] >= 2 and not closed(best):
        play sound "audio/sfx/buzz.ogg"
        if best == "morgan":
            phone "{b}Morgan{/b}\nI saw. Sorry. Not sorry. I'm at the taxi rank being furious at Lisbon. Come and be furious with me."
        elif best == "kiki":
            phone "{b}Kiki 💗{/b}\nhey. I saw. you ok? Pop Con has a spare badge and Señor Bubbles has a spare seat in my taxi. no pressure. some pressure."
        else:
            phone "{b}Simone{/b}\nThe party's still going. Rooftop, Alfama. Champagne's on me. Don't fall in love with me."
    $ unlock_ending("clean_break")
    jump game_end


label end_caught:
    sd "She doesn't run to him. She waits for him to come to her. Then she turns the sign around."
    sd "On the back, in marker: SO WHO WAS IT?"
    menu:
        "\"Nobody. Klara, nobody.\"":
            kl "Wrong answer. You get one more."
        "\"Can we do this outside?\"":
            kl "No. We'll do it here. The cleaner's been very patient."
        "Say nothing":
            kl "Okay. I'll go first, then."
    if hug_found:
        $ ev = ", ".join(EVIDENCE_TEXT[e] for e in hug_evidence)
        kl "You've got [ev]. You didn't even check. That's the part I can't get over. You didn't even check."
    if "on_stream" in flags:
        kl "Marta made me watch the clip four times. You looked happy. You haven't looked like that on FaceTime since spring."
    if "ignored_bait" in flags:
        kl "Six o'clock. Three calls. Declined, declined, declined. You know what I did? I opened the app that shows where your phone is. The Skyline Lounge, [player_name]. It doesn't open till March. You were in it for forty minutes."
    if "ema_met" in flags:
        sd "Behind Klara, a cream trench coat goes past towards the taxis. Ema sees him, sees the sign, and keeps walking, very slowly, so she can hear."
    kl "I've known for a while, I think. Since the summer. Your phone face down on every table. 'Dentist' calling you on a Sunday."
    menu:
        "\"Dentist really is a dentist.\"":
            kl "Dentists don't send aubergines, [player_name]."
        "\"I'm sorry.\"":
            kl "I know you are. You're always sorry after."
        "\"Since the summer? Why didn't you say?\"":
            kl "Because I wanted to be wrong. I wanted it so much."
    kl "I just wanted one nice New Year first."
    kl "I was going to ask you to move here. I'm not going to ask."
    sd "She hands him a bottle of champagne, still cold, a bow on it."
    menu:
        "Take it":
            th "It's still cold. She must have kept it in her bag, against her, for two hours."
        "\"Keep it. It's yours.\"":
            kl "It was ours. That's the whole problem."
    kl "Happy New Year, [player_name]. Get a taxi. Not with me."
    $ unlock_ending("caught")
    jump game_end


label end_got_away:
    sd "She runs at him. She hugs him so hard his ribs creak. She smells like oranges and the cold."
    kl "Happy New Year, liar."
    menu:
        "\"Happy New Year.\"":
            pass
        "Kiss her":
            sd "He kisses her. She tastes of the clementine she ate while she was waiting."
        "\"Liar? Me?\"":
            kl "It's a term of endearment. Mostly."
    if "ignored_bait" in flags:
        kl "You still owe me an explanation for six o'clock. I'm going to get it out of you. Slowly. Over many years."
    sd "She sniffs his collar, nose wrinkled, like a dog at a new park."
    kl "You smell like airport. Airport and... something. Duty Free?"
    menu:
        "\"Some woman sprayed me with a tester. I was defenceless.\"":
            kl "Poor baby. Assaulted by luxury."
        "\"Six hours. I smell like everything in that building.\"":
            kl "Mm. Shower first, then. Then the question. No. The question first. I can't wait."
    kl "Okay. The question. I've been holding it in for two weeks, I'm going to explode."
    kl "Move here. Live with me. Lisbon. Me. The neighbour's cat who opens the fridge. Say yes."
    menu:
        "\"Yes.\"":
            kl "YES. Okay. Okay! I'm crying in an airport. This is fine."
        "\"Can I think about it?\"":
            kl "...Sure. Think in the taxi. Out loud. With me."
    sd "In the taxi, Klara asleep on his shoulder, his phone buzzes in his pocket."
    if had_sex("simone"):
        phone "{b}Simone{/b}\nRooftop, Alfama, until six. Lisbon is a very small city."
    if had_sex("kiki"):
        phone "{b}Kiki 💗{/b}\nhappy new year!! Pop Con, day pass, my treat 💖 Señor Bubbles says hi"
    if "ema_sex" in flags:
        phone "{b}Ema{/b}\nI left him. On the first, like a grown-up. Lisbon's a small city, darling. The Skyline opens in March. I'll save you the daybed."
    if had_sex("morgan"):
        phone "{b}Morgan{/b}\nMy sister lives four streets from the address on your luggage tag. Small city. Happy New Year, liar."
    th "Lisbon is a very small city."
    $ unlock_ending("got_away")
    jump game_end


label end_secret_klara:
    sd "She runs at him. She hugs him so hard his ribs creak. She smells like oranges and the cold."
    kl "Happy New Year, liar."
    menu:
        "\"Happy New Year, Klara.\"":
            pass
        "Kiss her":
            sd "He kisses her. She tastes of the clementine she ate while she was waiting."
        "\"Liar? I've been an angel.\"":
            kl "We'll see."
    sd "She holds him at arm's length and looks him up and down, the way she looks at a building to see if it's still standing after an earthquake."
    kl "You look... like you. Just you. Tired and crumpled and mine."
    menu:
        "\"Tired, crumpled and yours.\"":
            kl "That's what I said. Don't steal my lines, I've had two hours to write them."
        "\"You look like you too.\"":
            kl "I look like a woman who's been in an arrivals hall since midnight. Hug me again."
    if "ignored_bait" in flags:
        kl "And you still owe me an explanation for six o'clock."
        menu:
            "\"I fell asleep. I swear.\"":
                kl "Mm. We'll see."
            "\"I'll tell you everything tomorrow.\"":
                kl "Tomorrow, then. I'm writing it down."
    th "Six hours. A whole airport. And nothing. Nothing I'd have to wash off before she hugged me."
    th "I don't know what to call that. I think it might be the first honest thing I've done this year."

    scene bg_klara_flat with fade
    $ place_caption(_("Alfama · Klara's flat · 03:10"))
    sd "Her flat at three in the morning: candles burnt down to stubs, the projector still throwing the frozen last frame of the fireworks across the living-room wall, two champagne glasses waiting on the table."
    kl "I had a whole speech. It's gone. Two hours in an arrivals hall and the speech is gone."
    menu:
        "\"Give me the long version anyway.\"":
            kl "No. It had slides."
        "Pour the champagne":
            sd "He pours. She drinks half of hers in one go, for courage."
        "Kiss her":
            kl "Not yet. Question first. I've waited fourteen months, you can wait one more minute."
    kl "So, short version. Fourteen months of FaceTime is enough. I don't want a boyfriend in another country. I want you here."
    kl "Move here. Live with me. That's the question."
    menu:
        th "The candles. Her. The fireworks frozen on the wall."
        "\"Yes.\"":
            kl "Yes?"
            p "Yes."
        "\"Yes. And I have a lot to tell you. But yes.\"":
            kl "Tell me tomorrow. Tonight you just say yes."
            p "Yes."
    kl "Good. Then come here. I've been waiting six hours longer than I planned."
    kl "Say it. I want to hear it out loud, not through a phone."
    menu:
        "\"I want you. I've missed you every single day.\"" (good=True):
            kl "I know. Me too."
        "\"I want you. Here. Not through a phone.\"":
            kl "Finally."

    cg "She undoes the yellow coat slowly, watching his face. Black lace underneath, exactly the photo she sent at quarter past ten, and a grin that says she's been planning this since October."
    menu:
        "\"Quarter past ten.\"":
            kl "You remembered the time. Good."
        "Tell her she's beautiful":
            kl "Say it again. Slower."
    cg "Fourteen months of goodnights through a screen, all at once. Her hands in his hair, the sofa too small, both of them laughing when the champagne glass goes over and neither of them stopping."
    menu:
        "Leave the glass":
            kl "Leave it. Leave the glass. Leave everything."
        "Kiss her until she stops laughing":
            kl "{dir}(against his mouth){/dir} Mm. Fourteen months. Don't stop."
    cg "The projector's light across both of them, frozen fireworks on her skin. She says his name like she did the very first time, and for once he isn't anywhere else in his head."
    cg "After. Tangled on the sofa under a blanket, the candles out, the sky over the river going grey. She's asleep on his chest, one hand still holding his shirt like he might leave."
    th "My phone buzzes once on the floor. Dentist, probably. Or the gym."
    menu:
        "Delete the number":
            th "I reach down, and for the first time, I delete the number instead of the message."
        "Turn the phone off and put it in a drawer":
            th "Off. In the drawer. Drawer shut. I come back to the sofa, and for the first time in a year there's nobody else in it."
    $ unlock_ending("secret_klara")
    jump game_end


## The gate closed and you weren't at it, and you weren't with anyone.
label missed_flight:
    hide screen clock_hud
    hide screen live_phone
    $ live_clear()
    scene bg_gate_b12 with fade
    $ play_place("gate_b12")
    sd "Gate B12. The desk is empty. The board says AW 318 · DEPARTED."
    agent "Sir. I'm so sorry. The gate closed at twenty past. I called your name. Twice. With feeling."
    menu:
        "\"With feeling?\"":
            agent "A great deal of feeling, sir. I put my whole chest into it."
        "\"Is there another flight?\"":
            agent "Tomorrow at ten. I'll save you the window. Happy New Year, sir."
    $ clock = 24 * 60
    sd "Midnight. He lies across three seats with his jacket over his face. Far away, outside the glass, fireworks go up over a city he isn't in."
    play sound "audio/sfx/ringtone.ogg"
    th "Klara. From a rooftop in Lisbon. Probably with a projector."
    menu:
        "Answer, and tell her everything":
            stop sound
            kl "Happy New Year! Are you over France?"
            p "Klara. I missed it. And I need to tell you why, and it isn't just tonight."
            sd "He tells her. It takes a long time. On the other end, the fireworks stop, and she doesn't hang up until he's finished."
            kl "Happy New Year, [player_name]."
            $ unlock_ending("clean_break")
        "Let it ring":
            sd "He lets it ring. The cleaner hums Auld Lang Syne, slightly wrong, and mops around his shoes."
            stop sound
    $ unlock_ending("stranded")
    jump game_end


## The end card for every ending, then back to the main menu.
label game_end:
    hide screen clock_hud
    hide screen live_phone
    $ quick_menu = False
    $ music_off(3.0)
    stop ambience fadeout 3.0
    scene black with fade
    show screen end_card
    with Dissolve(1.0)
    pause
    hide screen end_card
    with Dissolve(1.0)
    $ renpy.full_restart()
