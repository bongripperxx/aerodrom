## Klara: her messages and calls, which arrive wherever you are, at the next map after their time.
## Answering costs time; ignoring her costs trust. What's on you (evidence) shows in a selfie.
## What you tell her goes in Notes (ledger_add, systems/livephone.rpy); she checks some of it later by text.

## Klara writes or calls about every half hour. If you ignored her call in the Skyline Lounge with Ema (story/ema.rpy),
## she calls more (klara_x*), she remembers, and she calls in the middle of your later scenes (klara_interrupt).
define KLARA_EVENTS = [
    (18 * 60 + 10, "klara_0"),
    (18 * 60 + 30, "klara_1"),
    (18 * 60 + 50, "klara_x1"),
    (19 * 60 + 5, "klara_1b"),
    (19 * 60 + 40, "klara_2"),
    (20 * 60, "klara_2b"),
    (20 * 60 + 15, "klara_x2"),
    (20 * 60 + 45, "klara_3"),
    (21 * 60 + 15, "klara_4b"),
    (21 * 60 + 35, "klara_4c"),
    (21 * 60 + 50, "klara_4"),
    (22 * 60 + 15, "klara_5b"),
    (22 * 60 + 40, "klara_5"),
    (22 * 60 + 55, "klara_6"),
    ]

## Places that would be hard to explain in a selfie.
define SUSPICIOUS_PLACES = {
    "lounge": _("an airline lounge you don't have a ticket for"),
    "popcon": _("a closed convention booth full of mannequins"),
    "gate_c30": _("a dark, closed gate on the other side of the airport"),
    "bar": _("a bar"),
    "skyline": _("an empty lounge wrapped in plastic sheeting, with two glasses"),
    }

label klara_check:
    python:
        due = [lbl for t, lbl in KLARA_EVENTS if t <= clock and lbl not in klara_done]
    while due:
        $ lbl = due.pop(0)
        $ klara_done.add(lbl)
        call expression lbl
    return

## 18:30 · a text.
label klara_1:
    play sound "audio/sfx/buzz.ogg"
    $ phone_time = "18:30"
    phone "{b}Klara ❤{/b}\nSix hours 😩 what are you going to do with yourself?"
    menu:
        "\"Sleep at the gate, probably. Miss you.\"":
            $ ledger_add("plan", "sleep")
            phone "{b}Klara ❤{/b}\nSleep! Don't let anyone steal your shoes 😘"
        "\"Find a bar and think about you.\"":
            $ ledger_add("plan", "bar")
            phone "{b}Klara ❤{/b}\nOnly ONE drink. I want you awake at midnight 💛"
        "Leave it on read.":
            th "I'll answer later. I always say I'll answer later."
            $ suspect(1)
    $ phone_time = None
    return

## 19:40 · a call.
label klara_2:
    play sound "audio/sfx/ringtone.ogg"
    th "My phone rings. Klara, with the sunflower dress."
    $ ws = women_at(here)
    menu:
        "Answer (10 min)":
            stop sound
            kl "Hiii. Are you dying? You sound like you're dying."
            $ told = ledger_get("dinner")
            if told == "ramen":
                p "Slowly. They gave us twelve-euro vouchers. I had ramen. It was aggressively fine."
            elif told == "nothing":
                p "Slowly. They gave us twelve-euro vouchers. I haven't used mine. I'm saving myself for your bacalhau."
            else:
                p "Slowly. They gave us twelve-euro vouchers. I bought a tuna sandwich that tastes like a cardboard box that used to have a tuna in it."
                $ ledger_add("dinner", "tuna")
            kl "My poor baby. I made the apartment so nice for you. There are candles. Ines from upstairs lent me a projector so we can watch the fireworks from the roof on a big wall, which makes no sense, but she was so excited."
            kl "And I bought the good olives. The big green ones you pretend not to like and then eat the whole jar of."
            menu:
                "\"I don't pretend. I just like them quietly.\"":
                    kl "You like everything quietly. It's very annoying. I like things loudly."
                "\"You didn't have to do all that.\"":
                    kl "I know I didn't have to. That's what makes it nice, stupid."
                "\"I miss you.\"":
                    kl "...Say that again but slower, I'm recording it for when you annoy me."
                    $ suspect(-1)
            if ws:
                sd "Behind him, someone laughs. A woman. Close."
                kl "...Who's that?"
                menu:
                    "\"Some woman at the next table. The whole airport is losing it.\"":
                        $ ledger_add("laugh", "woman")
                        kl "Hm. Okay. Sounds like she's having more fun than you."
                        $ suspect(1)
                    "\"The TV. There's a comedy on in here.\"":
                        $ ledger_add("laugh", "tv")
                        kl "In an airport? Okay, weirdo."
            kl "Okay, go. Charge your phone. I want you at midnight. I mean it."
            menu:
                "\"I'll be there. In spirit. Over France.\"":
                    kl "Over France. I love you."
                "\"Phone's on a hundred percent. For you.\"":
                    kl "Liar. Eighty. I love you."
            p "Love you."
            th "I mean it. That's the thing nobody believes about people like me. I always mean it."
            $ spend(10)
        "Decline, and text \"in the loo, call you later\"":
            stop sound
            $ phone_time = "19:41"
            phone "{b}Klara ❤{/b}\nlol ok. Later later?"
            $ flags.add("owes_call")
        "Let it ring.":
            th "It rings for a long time. Then it stops, and that's worse."
            stop sound
            $ suspect(1)
    $ phone_time = None
    return

## 20:45 · she wants a selfie.
label klara_3:
    play sound "audio/sfx/buzz.ogg"
    $ phone_time = "20:45"
    phone "{b}Klara ❤{/b}\nSend me a selfie. I miss your stupid face 🥺"
    $ where_txt = SUSPICIOUS_PLACES.get(here)
    menu:
        "Take one now, here":
            if where_txt:
                th "Behind my stupid face: [where_txt]."
                phone "{b}Klara ❤{/b}\n...where ARE you?"
                menu:
                    "\"Got bored, went exploring. Airport tourism.\"":
                        $ ledger_add("where", "exploring")
                        phone "{b}Klara ❤{/b}\nok weirdo 😂"
                        $ suspect(1)
                    "\"Long story. Tell you at midnight.\"":
                        $ ledger_add("where", "later")
                        phone "{b}Klara ❤{/b}\nI'll hold you to that."
                        $ suspect(2)
            elif "lipstick" in evidence:
                th "I send it before I see it. Black lipstick, a smear of it, right on my collar."
                phone "{b}Klara ❤{/b}\nIs that... makeup on your shirt??"
                p "Pen. Exploded pen. Airport pens are cursed."
                phone "{b}Klara ❤{/b}\nA black pen. Ok."
                $ suspect(2)
            elif "glitter" in evidence:
                th "Pink glitter catches the flash, all down one side of my jacket. I look like a disco ball that's lost a fight."
                phone "{b}Klara ❤{/b}\nwhy are you SPARKLING"
                p "Duty Free tester. A child attacked me with a glitter spray."
                phone "{b}Klara ❤{/b}\nA child. Sure 😂"
                $ suspect(1)
            else:
                phone "{b}Klara ❤{/b}\nThere he is 😍 Tired, but mine."
                $ suspect(-1)
        "Send an old one from this afternoon":
            th "A selfie from 17:20, at the gate, before any of this. Before is a very nice place."
            phone "{b}Klara ❤{/b}\nThere he is 😍 ...why is the board behind you saying ON TIME?"
            p "Old board. They're slow to update. Like me."
            $ suspect(1)
            $ flags.add("old_selfie")
        "\"Phone's on 4%%, saving it for midnight\"":
            $ ledger_add("battery", "low")
            phone "{b}Klara ❤{/b}\nThere are chargers EVERYWHERE in airports babe"
            $ suspect(1)
    $ phone_time = None
    return

## 21:50 · her selfie from the flat, and she wants one back: with the board behind you this time.
label klara_4:
    play sound "audio/sfx/buzz.ogg"
    $ phone_time = "21:50"
    $ ws = women_at(here)
    $ where_txt = SUSPICIOUS_PLACES.get(here)
    $ ev_seen = sorted(e for e in evidence if e != "perfume")
    phone "{b}Klara ❤{/b}\nok. LOOK what I did 🕯️"
    cg "Klara's selfie, in her flat in Alfama, in his old T-shirt. Candles on every surface, the projector throwing a test pattern onto the church wall across the street, and on the table a cardboard sign she's covering with her hand, laughing. The cat is a blur at the edge of the frame, carrying something that might once have been chorizo."
    menu:
        th "She's counted the candles. I can tell from her face that she's counted them."
        "\"What does the sign say?\"":
            phone "{b}Klara ❤{/b}\nLATER. later means later 🙈"
        "\"I can see an L.\"":
            phone "{b}Klara ❤{/b}\nyou can see NOTHING"
        "\"Is the cat stealing chorizo?\"":
            phone "{b}Klara ❤{/b}\nhe's a free spirit. Ines says the candles are a fire hazard. Ines is a fire hazard"
    phone "{b}Klara ❤{/b}\nyour turn. a real one this time. with the board behind you, I want to see your sad little gate 🥺"
    menu:
        "Take one here, now":
            if here == "gate_b12":
                th "Behind me: the carpet, the broken charging socket, the board. AW 318 · LISBON · 23:40. The saddest photo I've ever taken."
                phone "{b}Klara ❤{/b}\nomg it's so beige. get out of there. come home"
            elif where_txt:
                th "Behind my face: [where_txt]. No board anywhere."
                phone "{b}Klara ❤{/b}\nthat's not a gate. where ARE you?"
                menu:
                    "\"Exploring. Six hours, I've seen everything twice.\"":
                        $ ledger_add("where", "exploring")
                        phone "{b}Klara ❤{/b}\nyou hate exploring. you stayed in the hotel in Rome for two days because 'Rome is a lot'"
                        $ suspect(1)
                    "\"Long story. Tell you at midnight.\"":
                        $ ledger_add("where", "later")
                        phone "{b}Klara ❤{/b}\nyou keep saying that"
                        $ suspect(2)
                    "Take another one, of the window and the snow":
                        th "The runway, the snow, a plane taxiing with all its lights on. It's genuinely beautiful."
                        phone "{b}Klara ❤{/b}\n...ok that's pretty. you're forgiven for whatever that first one was"
            else:
                th "Behind me: a bit of terminal. No board. Close enough."
                phone "{b}Klara ❤{/b}\nthat's not the gate 🤨"
                menu:
                    "\"The board's right there. Out of shot. Trust me.\"":
                        phone "{b}Klara ❤{/b}\nmm"
                    "\"Getting a coffee. The gate coffee is a crime.\"":
                        $ ledger_add("where", "coffee")
                        phone "{b}Klara ❤{/b}\nok coffee snob 😂"
            if ev_seen:
                $ ev = ", ".join(EVIDENCE_TEXT[e] for e in ev_seen)
                th "I look at it after I've sent it, which is the wrong order. In the photo: [ev]."
                phone "{b}Klara ❤{/b}\n...babe. what is that. ON you"
                menu:
                    "\"What's what?\"":
                        phone "{b}Klara ❤{/b}\nzoom in. that."
                    "\"Airport. Everything rubs off on you in here.\"":
                        phone "{b}Klara ❤{/b}\nmm. everything."
                    "Send a laughing emoji":
                        phone "{b}Klara ❤{/b}\ndon't 😂 me. why are you 😂ing"
                $ suspect(len(ev_seen))
            if ws:
                th "And behind me, slightly out of focus, someone from our flight, looking straight into the lens."
                phone "{b}Klara ❤{/b}\nwho's the girl behind you"
                menu:
                    "\"What girl?\"":
                        phone "{b}Klara ❤{/b}\nthe one looking at you. never mind"
                    "\"Never seen her before.\"":
                        phone "{b}Klara ❤{/b}\nshe's looking at you like she has"
                    "\"Someone from our flight.\"":
                        phone "{b}Klara ❤{/b}\nmm. a very photogenic someone"
                $ suspect(1)
            if here == "gate_b12" and not ev_seen and not ws:
                phone "{b}Klara ❤{/b}\nthere he is. tired. nice. coming home 😍"
                $ suspect(-1)
            $ spend(5)
        "Send the old one from this afternoon":
            if "old_selfie" in flags:
                phone "{b}Klara ❤{/b}\nthat's the same photo. the SAME photo babe. same face, same board saying ON TIME"
                p "It's a good photo."
                phone "{b}Klara ❤{/b}\nit WAS"
                $ suspect(2)
            else:
                th "17:20, at the gate, before any of this. Before is a very nice place."
                phone "{b}Klara ❤{/b}\n...why does the board say ON TIME"
                p "Old board. They're slow to update. Like me."
                $ suspect(1)
            $ flags.add("old_selfie")
        "Leave her on seen":
            phone "{b}Klara ❤{/b}\nseen 21:51. ok."
            $ suspect(1)
            $ phone_time = None
            return
    phone "{b}Klara ❤{/b}\nI'm nervous. isn't that stupid? four years and I'm nervous about you coming home"
    menu:
        "\"It's not stupid. I'm nervous too.\"":
            phone "{b}Klara ❤{/b}\ngood. then we're nervous together. that's basically a relationship"
            $ suspect(-1)
        "\"Don't be. It's just me.\"":
            phone "{b}Klara ❤{/b}\nthat's why I'm nervous, idiot. it's you"
        "\"So what's on the sign?\"":
            phone "{b}Klara ❤{/b}\nnice try. you'll see it at arrivals. you'll love it. or you'll hate it. one of the two"
    phone "{b}Klara ❤{/b}\ntwo hours. then the question ❤"
    $ phone_time = None
    return

## 22:40 · her little sister has news.
label klara_5:
    play sound "audio/sfx/buzz.ogg"
    $ phone_time = "22:40"
    phone "{b}Klara ❤{/b}\nomg Marta says her fave streamer is stuck at YOUR airport. kikiboom?? pink hair? have you seen her"
    if "on_stream" in flags:
        phone "{b}Klara ❤{/b}\n[[screenshot: a café, a pink cardigan, and behind it, very clearly, you]\n...babe is that YOU"
        menu:
            "\"Ha! She asked a random guy to play a stream game. I'm famous now.\"":
                phone "{b}Klara ❤{/b}\nMarta says you were \"giving boyfriend\". Her words."
                $ suspect(2)
            "\"Lots of guys have this jacket.\"":
                phone "{b}Klara ❤{/b}\nIt's the jacket I bought you. It has my coffee stain on the sleeve."
                $ suspect(3)
    else:
        menu:
            "\"Pink hair, two buns? Saw her at the food court.\"":
                phone "{b}Klara ❤{/b}\nMarta is SCREAMING. Get me an autograph lol"
            "\"Haven't seen anyone. Just sad people and croissants.\"":
                phone "{b}Klara ❤{/b}\nsad croissant boy 🥐 almost home"
    $ phone_time = None
    return

## At the gate, any time: call her yourself.
label klara_call_voluntary:
    $ flags.add("called_klara")
    th "I call her. She picks up on the first ring, like she was holding the phone."
    kl "You called me! You never call me. Are you dying?"
    menu:
        "\"I just wanted to hear you.\"":
            kl "...That's the nicest thing you've said to me since October."
        "\"Only a little. Delay-related.\"":
            kl "Poor baby. Tell me everything. No. Tell me nothing, let me talk."
        "\"I missed you.\"":
            kl "{dir}(a little silence){/dir} ...Okay, now I'm worried. In a nice way."
    sd "They talk about nothing for a quarter of an hour: her boss, the projector, the neighbour's cat who has learned to open the fridge."
    kl "He took a whole chorizo. A whole one. He dragged it down the stairs like a fox with a chicken. Ines says he's a genius. I say he's a criminal."
    menu:
        "\"He's a genius.\"":
            kl "Don't take Ines's side. Nobody takes Ines's side."
        "\"He's a criminal.\"":
            kl "THANK you. Finally. Somebody in this relationship with sense."
        "\"Get the cat a lawyer.\"":
            kl "He doesn't need a lawyer. He has Ines."
    kl "Can I ask you something? And you have to answer straight away, without thinking."
    menu:
        "\"Okay.\"":
            pass
        "\"That sounds dangerous.\"":
            kl "It is. Ready? No thinking."
    kl "Are you happy? Like, right now, in general. With us."
    menu:
        "\"Yes.\"":
            kl "You paused before the yes. Tiny pause. I'm an architect, I measure things."
            kl "It's okay. I paused too, when I asked myself. Long distance is hard. It's going to be easier soon. I promise."
        "\"I don't know. I want to be.\"":
            kl "...Okay. Thank you for not just saying yes."
            kl "I want you to be too. That's sort of what the question at midnight is about."
            $ suspect(-1)
        "\"Why are you asking?\"":
            kl "Because Marta asked me the same thing this morning and I said yes really fast, and then I went and cleaned the bathroom for an hour."
    kl "Okay. Go. I'll see you at the bottom of the escalator with a sign that says LIAR on it. As a joke. Because you lied about boarding."
    menu:
        "\"Very funny.\"":
            kl "I thought so."
        "\"Make it say MINE instead.\"":
            kl "Ooh. Okay. Maybe both. Double-sided."
    $ flags.discard("owes_call")
    $ suspect(-1)
    $ spend(15)
    return


## 18:50 and 20:15, only if you ignored her: she calls again. And again.
label klara_x1:
    if "ignored_bait" not in flags:
        return
    play sound "audio/sfx/ringtone.ogg"
    th "Klara. Again. Fourth time since six."
    call klara_x_call
    return

label klara_x2:
    if "ignored_bait" not in flags:
        return
    play sound "audio/sfx/ringtone.ogg"
    th "Klara. She has never called me this much in four years. She can feel it. Women can always feel it."
    call klara_x_call
    return

label klara_x_call:
    menu:
        "Answer (5 min)":
            stop sound
            kl "Oh, so the phone does work."
            kl "I'm not angry. I'm twenty-eight, I'm past angry, I do curious. Where are you, right now, this second?"
            $ ws = women_at(here)
            if ws or here in SUSPICIOUS_PLACES:
                p "Just... walking around."
                kl "Walking around. Hm. You're out of breath, walking around."
                $ suspect(1)
            else:
                p "At the gate. Look, I'll send you a picture of the carpet."
                $ ledger_add("where", "gate")
                kl "Send me the carpet. I want to see the carpet."
            $ spend(5)
        "Let it ring":
            th "It rings out. Then a text, which is worse."
            stop sound
            $ phone_time = clock_text()
            phone "{b}Klara ❤{/b}\nOk."
            $ phone_time = None
            $ suspect(1)
    return

## 19:05 · a text.
label klara_1b:
    play sound "audio/sfx/buzz.ogg"
    $ phone_time = "19:05"
    if "ignored_bait" in flags:
        phone "{b}Klara ❤{/b}\nSo who was so important at six that you couldn't pick up three times?"
        menu:
            "\"Phone was on silent in my bag. I'm so sorry, Klara.\"":
                phone "{b}Klara ❤{/b}\nIt said 'declined'. Silent doesn't say declined."
                $ suspect(1)
            "\"I fell asleep at the gate. Woke up to your calls and panicked.\"":
                phone "{b}Klara ❤{/b}\nmm. ok. Sleepyhead."
            "\"Does it matter? I'm here now.\"":
                phone "{b}Klara ❤{/b}\nIt matters a bit, yes."
                $ suspect(1)
    else:
        phone "{b}Klara ❤{/b}\nInes brought the projector up. It's a LOT of projector. We're going to watch the fireworks on the side of the church 😂"
    $ phone_time = None
    return

## 21:15 · a call: she's bored.
label klara_4b:
    play sound "audio/sfx/ringtone.ogg"
    th "Klara. Just calling, she says, before I've even said hello."
    menu:
        "Answer (5 min)":
            stop sound
            kl "I'm bored. Ines is doing the dishes and singing Amália. Talk to me. Tell me something you've never told me."
            menu:
                "\"I'm scared of your question.\"":
                    kl "...Good. So am I. That's how you know it's a real one."
                    $ suspect(-1)
                "\"I once ate a whole cake in the car before your birthday and told you the bakery was closed.\"":
                    kl "I KNEW it. I knew it! The bakery is never closed!"
            $ spend(5)
        "Let it ring":
            stop sound
            if "ignored_bait" in flags:
                th "Again. Again, Klara. Again, me."
                $ suspect(2)
            else:
                $ suspect(1)
    return

## 22:15 · a picture.
label klara_5b:
    play sound "audio/sfx/buzz.ogg"
    $ phone_time = "22:15"
    phone "{b}Klara ❤{/b}\n[[photo: the yellow coat, open, and under it black lace and nothing else]\nPreview of what's waiting for you 😏 Don't look in public."
    if "ignored_bait" in flags:
        phone "{b}Klara ❤{/b}\nIf you pick up next time, that is."
    menu:
        "\"I looked in public. I regret nothing.\"":
            phone "{b}Klara ❤{/b}\nGood. Two hours. Hurry."
        "\"Klara, you're going to kill me.\"":
            phone "{b}Klara ❤{/b}\nThat's the plan 😘"
    th "Two hours to Lisbon, and a woman who sends me that, and I'm in an airport doing... this."
    $ phone_time = None
    return

## In the middle of a later scene, if you ignored her the first time: she calls again.
label klara_interrupt(w):
    if "ignored_bait" not in flags:
        return
    $ wn = WOMAN_NAMES[w]
    play sound "audio/sfx/ringtone.ogg"
    sd "His phone. Again. KLARA ❤, on the floor, lighting up the ceiling."
    menu:
        th "[wn] looks at the phone, then at me."
        "Answer it, quickly":
            stop sound
            kl "Why are you out of breath?"
            p "Stairs. Airports have so many stairs."
            kl "You're on a flat floor in a terminal, [player_name]. I'm an architect. I know what a terminal floor looks like."
            sd "She hangs up first. [wn] is sitting back on her heels, waiting, not smiling."
            $ suspect(1)
            $ spend(5)
        "Turn it off":
            stop sound
            sd "He turns it off. The screen goes black. Somehow the black is louder."
            $ suspect(1)
    return

## 18:10 · a picture.
label klara_0:
    play sound "audio/sfx/buzz.ogg"
    $ phone_time = "18:10"
    phone "{b}Klara ❤{/b}\n[[photo: a bottle of champagne in a fridge, wearing a tiny paper party hat]\nHe's waiting for you too 🍾 Ines made him a hat"
    menu:
        "\"Tell him to stay cold. I'll be there.\"":
            phone "{b}Klara ❤{/b}\nHe says he's always cold. He's a champagne. That's his whole thing 😂"
        "Send a heart.":
            phone "{b}Klara ❤{/b}\n💛💛💛"
        "Leave it for later.":
            th "Later. Everything with Klara is later."
    $ phone_time = None
    return

## 20:00 · a voice note.
label klara_2b:
    play sound "audio/sfx/buzz.ogg"
    $ phone_time = "20:00"
    phone "{b}Klara ❤{/b}\n🎤 Voice message · 0:41"
    menu:
        "Listen to it":
            kl "{dir}(voice note, a little breathless){/dir} Okay, so, update. The cat got into the fridge again. He took the chorizo. Ines chased him down the stairs in her slippers. I'm crying. I wish you were here to see it. Okay. That's it. That's the update. Bye. Love you. Bye."
            th "Forty-one seconds of Klara laughing at a cat. I listen to it twice."
            menu:
                "\"Justice for the chorizo.\"":
                    phone "{b}Klara ❤{/b}\nJUSTICE 😭 he's sleeping on it now. on the chorizo."
                "\"I wish I was there too.\"":
                    phone "{b}Klara ❤{/b}\nSoon 💛"
                    $ suspect(-1)
        "Not now":
            th "Forty-one seconds. I don't have forty-one seconds. That's a lie. I have six hours."
            if "ignored_bait" in flags:
                $ suspect(1)
    $ phone_time = None
    return

## 21:35 · she bought him something.
label klara_4c:
    play sound "audio/sfx/buzz.ogg"
    $ phone_time = "21:35"
    phone "{b}Klara ❤{/b}\ndid you eat?? 🥺 not a sandwich. FOOD."
    phone "{b}Klara ❤{/b}\nalso I bought you socks with little codfish on them. they're under the tree. act surprised"
    menu:
        "\"I'll act so surprised you'll get suspicious.\"":
            phone "{b}Klara ❤{/b}\nI'm always suspicious of you 😘 it's how I show love"
            th "I hope that's a joke."
        "\"I ate. Ramen. It was fine.\"":
            phone "{b}Klara ❤{/b}\n'fine'. ok. I made bacalhau. it's in the fridge. guarded by the cat."
        "\"You're too good to me.\"":
            phone "{b}Klara ❤{/b}\nI know. Remember it at midnight."
    $ phone_time = None
    return

## 22:55 · just before boarding: is he really at the gate?
label klara_6:
    play sound "audio/sfx/buzz.ogg"
    $ phone_time = "22:55"
    phone "{b}Klara ❤{/b}\nAre you at the gate?? Send me the board. I want to see the word BOARDING with my own eyes 😂"
    if here == "gate_b12":
        menu:
            "Send her the board":
                th "AW 318 · LISBON · BOARDING 23:00. I send it. She sends back eleven exclamation marks."
                $ suspect(-1)
            "\"I'm here. Trust me.\"":
                phone "{b}Klara ❤{/b}\nok ok. I trust you 💛"
    else:
        $ where_txt = PLACES[here][0]
        th "I'm not at the gate. I'm at [where_txt]. The board is a five-minute walk away, and she'll know if I send an old one."
        menu:
            "\"Walking there now. Two minutes.\"":
                phone "{b}Klara ❤{/b}\nWalk faster 😂 I'm watching the app"
            "Send the screenshot from the airline app instead":
                phone "{b}Klara ❤{/b}\nThat's the app, babe. I have the app. I asked for the BOARD."
                $ suspect(1)
            "Don't answer":
                $ suspect(1)
    $ phone_time = None
    return
