## Gifts: what you bought (systems/shops.rpy), given to whoever you bought it for, or didn't.
## One gift each time you get closer to her (and one for Ema). Her favourite opens a short extra scene and comes
## back later in the night; the wrong thing costs a little (♡ −1). Klara gets hers at arrivals.

default axolotl_name = "Pequeño"

label gift_offer(w):
    if not bag:
        return
    if w == "ema":
        if "ema_met" not in flags or "ema_no" in flags:
            return
    elif not known(w) or closed(w):
        return
    $ gk = gift_key(w)
    if gk in gifts or gk in gift_skip:
        return
    python:
        items = [(_("Give her %s  %s") % (ITEMS[k][5], ITEMS[k][2]), k) for k in bag]
        items.append((_("Keep it for later"), None))
        renpy.say(th, _("Something in my bag for %s?") % WOMAN_NAMES[w], interact=False)
        pick = renpy.display_menu(items)
    if pick is None:
        $ gift_skip.add(gk)
        return
    call gift_give(w, pick)
    return

label gift_give(w, k):
    $ bag.remove(k)
    $ gifts[gift_key(w)] = k
    $ t = taste(w, k)
    $ gname = ITEMS[k][5]
    if w in THEMES:
        $ play_theme(w)
    if t == 3:
        call expression "gift_%s_loved" % w
        $ flags.add("loved_gift_" + w)
        $ point(w, 3)
    else:
        call expression "gift_%s_react" % w pass (k, t)
        if t > 0:
            $ point(w, t)
        else:
            $ cool(w)
    return


## Morgan: dark, honest, a little bit dead inside, on purpose.
label gift_morgan_loved:
    sd "He holds out the black rose. She doesn't take it straight away. She looks at it the way she looks at everything: properly, for a long time, as if it might be lying."
    mo "It's dyed."
    menu:
        "\"The florist said.\"":
            mo "I know it's dyed."
        "\"Everybody's a little bit dyed.\"":
            mo "{dir}(almost a laugh){/dir} Don't be profound at me with a flower in your hand."
        "\"Is that a no?\"":
            mo "I didn't say no. I said it's dyed."
    mo "You can see the blue in the veins. There's no such thing as a real black rose. They're all a little bit of a lie."
    sd "She takes it and turns it in her fingers, and something crosses her face that she'd rather he hadn't seen."
    mo "Nobody gives me flowers. They think I'll find it ironic. Or they're scared I'll put them on someone."
    menu:
        "\"I thought you'd like it.\"":
            mo "I do. That's the problem. I've got a reputation."
        "\"You can put it on me, if you want.\"":
            mo "{dir}(a short, surprised laugh){/dir} Don't tempt me. You'd look very peaceful."
        "Say nothing. Let her look at it.":
            sd "He says nothing. Neither does she. It's the most comfortable silence he's had all year."
    sd "She snaps the stem short and threads the rose through the top buttonhole of her long black coat."
    mo "There. Now I look like a widow with excellent taste. Thank you. Don't make a big thing of it."
    return

label gift_morgan_react(k, t):
    if k == "book":
        sd "She reads the back cover. Then the first page. Then she looks at him over the top of it."
        mo "Carmilla. A vampire, a castle, a girl who can't sleep. Eighteen seventy-two. You either know exactly what you're doing, or you got lucky."
        p "Bit of both."
        mo "Honest. Fine. I'm keeping it."
    elif k == "whisky":
        mo "Islay. It tastes like a bonfire somebody put out with the sea."
        mo "I'll drink it at my sister's party, in the bathroom, alone, like a civilised person. Thank you."
    elif k == "cactus":
        mo "It's prickly and it survives on nothing."
        p "Reminded me of someone."
        mo "...Careful. That was nearly a compliment. I'm calling him Vlad."
    elif k == "sour":
        mo "Sour. Good. Sweet things are for people who haven't been disappointed yet."
        sd "She eats a neon worm with enormous seriousness, and then, when she thinks he isn't looking, another two."
    elif k == "sunflowers":
        sd "She holds the sunflowers at arm's length, like a cat somebody has handed her at a party."
        mo "They're looking at me. All of them. Cheerfully."
        mo "I'll give them to my sister. She'll think I've had a breakdown. Thank you, I suppose."
    elif k == "red_rose":
        mo "One red rose, in a plastic tube."
        mo "This is what men give women in films right before something terrible happens to one of them."
    elif k == "perfume":
        mo "{dir}(one sniff, at arm's length){/dir} Candyfloss. I'd smell like a children's party. At my work, that's a very bad sign."
    elif k == "lipstick":
        mo "Red."
        p "It's called Riot."
        mo "I know what it's called. I haven't worn a colour since twenty fifteen. It was a mistake then too."
    else:
        sd "She turns [gname] over in her hands like evidence."
        mo "Hm. Thank you. I'm bad at being given things. That was me being good at it."
    return


## Kiki: anything that isn't for the stream.
label gift_kiki_loved:
    sd "He puts the tiny pink axolotl on the table in front of her. Kiki stops talking in the middle of a word, which he has never seen happen."
    ki "...No."
    menu:
        "\"Yes.\"":
            ki "NO."
        "\"He was lonely in the shop.\"":
            ki "Don't. Don't say that. I'm going to cry on him."
        "Slide it a little closer":
            sd "He nudges it across the table. She puts both hands over her mouth."
    ki "No. Shut UP. Is that a baby Bubbles? That's Señor Bubbles' little cousin from the provinces."
    sd "She holds it up to Señor Bubbles, the big one, face to face, and does both voices."
    ki "{dir}(deep voice){/dir} \"Who is this.\" {dir}(tiny voice){/dir} \"I'm your cousin, Señor. From Porto.\" {dir}(deep voice){/dir} \"I have no cousins.\""
    menu:
        "\"His name is Pequeño.\"":
            $ axolotl_name = "Pequeño"
            ki "PEQUEÑO. Oh my god. You named him. You're his godfather now, that's the law."
        "\"He's Señor Bubbles' bodyguard.\"":
            $ axolotl_name = "the bodyguard"
            ki "A tiny bodyguard!! He's so small and so serious. I'd die for him."
        "\"Let chat name him.\"":
            ki "NO. Chat named my last plant 'Plant Plant' and it died. You name him."
            p "...Gerald."
            $ axolotl_name = "Gerald"
            ki "Gerald. Perfect. Gerald the axolotl."
    sd "She clips him to her phone, between a charm shaped like a dumpling and one shaped like a very small ghost, and holds the phone to her chest like a locket."
    ki "Nobody buys me things that aren't for the stream. This isn't for the stream. This is for me. 🥺"
    ki "I'm saying the emoji out loud now. That's how much this means."
    return

label gift_kiki_react(k, t):
    if k == "sour":
        ki "SOUR WORMS. You KNOW me. 😭 Nobody knows me. Chat thinks I like strawberries. I hate strawberries. I just look like I like strawberries."
    elif k == "powerbank":
        ki "A POWER BANK?? I'm on three percent. You're literally my hero."
        ki "This is the most romantic thing anyone's ever given me and it's a battery."
    elif k in ("sunflowers", "peonies"):
        ki "FLOWERS? For me? Nobody gives me flowers, they give me merch."
        sd "She buries her face in them and comes up with pollen on her nose, and doesn't notice, and he doesn't tell her."
    elif k == "perfume":
        ki "It smells like a pop song!! I'm going to smell like a pop song on stage tomorrow. You're getting credited."
    elif k == "chocolate":
        ki "The BIG one. Chat is going to watch me eat this entire thing live and they're going to be so proud of me."
    elif k == "lipstick":
        ki "Riot!! I'm doing a swatch on stream. It's going to look insane on me. In a good way. Probably."
    elif k == "cactus":
        ki "A baby cactus!! His name is Spike. Señor Bubbles has a brother now. A pointy one."
    elif k == "whisky":
        ki "Whisky?? 😭 I'm a strawberry daiquiri girl. Even though I hate strawberries. It's complicated."
        sd "She sniffs it and makes a face like a cat that's found a lemon."
        ki "It smells like a pirate's sock. I'll give it to the stag party. They'll think I'm cool."
    else:
        ki "For me?? Thank youuu 🥺"
        sd "She holds [gname] up to the light like a prize, and takes a photo of it, and doesn't post it."
    return


## Simone: she has everything, and she knows what everything costs.
label gift_simone_loved:
    sd "He hands her the pouch: grey, fluffy airport slippers, folded flat. Simone looks at them as if he has handed her a dead pigeon."
    si "What is this."
    menu:
        "\"You've walked on those heels for six hours. Faster than me. I've been watching.\"":
            pass
        "\"Slippers. For after the heels. I've been watching you walk.\"":
            pass
        "\"A bribe, on behalf of your feet.\"":
            si "My feet don't take bribes."
            p "They've been in those heels for six hours. I've been watching. They'll take anything."
    si "Everyone watches my heels. Nobody has ever looked at my feet."
    sd "A long pause. Then she sits, unbuckles one heel, then the other, and puts the slippers on with the dignity of a queen being crowned in a car park."
    sd "She closes her eyes. A small, entirely involuntary sound escapes her."
    si "...Oh. Oh, that's obscene."
    menu:
        "\"You look great.\"":
            si "I look like a divorcée at a spa. Don't lie to me. ...Do it again in a minute."
        "\"Better than champagne?\"":
            si "Don't be ridiculous. ...Close. Very close. Don't tell the house."
        "Say nothing, and smile.":
            si "Stop smiling. I can hear you smiling."
    si "If you tell a single person I wore these, I'll have you killed. I know people in logistics."
    return

label gift_simone_react(k, t):
    if k == "whisky":
        si "Islay. A man who buys whisky for a champagne woman is either very brave or very clever."
        si "I'll take it as clever. Don't prove me wrong."
    elif k == "peonies":
        si "Peonies. Good. Never roses. Roses are what men buy when they've run out of ideas."
    elif k == "scarf":
        sd "She runs the silk through her fingers, once, and looks at him, and he has the strong feeling of being audited."
        si "Real silk. Sea blue. This was for somebody else, wasn't it?"
        si "It's for me now. I'll wear it to the launch, and you'll know, and she won't. That's the most fun a scarf has ever been."
    elif k == "champagne":
        si "Maison Dubois. The competition."
        si "You've bought me the competition. In a half-bottle."
        si "I'll pour it down the sink at the launch in front of their regional manager. Thank you, actually. That'll be fun."
    elif k == "red_rose":
        si "A single red rose in a plastic tube. Darling. I'm not on a dating show."
    elif k == "perfume":
        si "{dir}(one sniff){/dir} Candyfloss and pear. I'd smell like a fourteen-year-old's birthday party. Give it to someone who still has those."
    else:
        si "How sweet. I don't do sweet, but I'll make an exception for the gesture."
        sd "She drops [gname] into her enormous bag without looking at it, which, from Simone, is a kind of tenderness."
    return


## Ema: taste, and a long memory for bad husbands.
label gift_ema_loved:
    sd "He brings the peonies out from behind his back. Ema takes her glasses off, which he is learning is what she does instead of being surprised."
    em "Peonies. In December. In an airport."
    em "Do you know what I put in every room I've ever designed? Before the furniture. Before the lamps. A vase of peonies, to see if the light's right."
    em "If the peonies look good, the room's right. If they don't, I start again."
    menu:
        "\"And do they look good here?\"":
            em "{dir}(looking at him, not at the flowers){/dir} The light's very good in here. Suddenly."
        "\"I just liked the colour.\"":
            em "Don't spoil it. You were clever by accident. It's a lovely look on a man."
        "\"Lucky guess.\"":
            em "There's no such thing, darling. There's taste, and there's the other thing."
    sd "She puts them in an ice bucket from the unopened bar, arranges them with three quick twists of her wrist, and steps back to look."
    em "There. Now it's a room."
    return

label gift_ema_react(k, t):
    if k == "champagne":
        em "Oh, now you're speaking my language. Is it cold? It's cold. Good boy."
    elif k == "scarf":
        em "Silk. You have taste, or a sister with taste. I won't ask which."
    elif k == "red_rose":
        em "One red rose. Old-fashioned. I'm old-fashioned. Don't tell anyone, I have clients."
    elif k == "whisky":
        em "Islay. My ex-husband drank this. Badly. I'll drink it well."
    elif k == "powerbank":
        em "A power bank. How... practical."
        em "Rafael bought me a dehumidifier for our tenth anniversary. You're in excellent company."
    elif k == "perfume":
        em "Candyfloss and pear. Darling, I'm forty-one. I'd smell like I was trying."
    else:
        em "For me? That's sweet. I'll pretend I'm not touched."
    return


## Arrivals: what's left in the bag for Klara. Each one counts, unless she already knows something's wrong.
label klara_gifts:
    if "sunflowers" not in bag and "scarf" not in bag:
        return
    $ guilty = suspicion >= 3
    if "sunflowers" in bag:
        $ bag.remove("sunflowers")
        sd "He comes down the escalator with the sunflowers held out in front of him like a shield. They have survived security, the overhead locker and a toddler in row 24."
        if guilty:
            kl "Sunflowers. Like my dress."
            kl "That's very sweet. That's the kind of sweet men do when they've done something."
        else:
            kl "SUNFLOWERS. Like my dress! You remembered the dress!"
            $ suspect(-1)
    if "scarf" in bag:
        $ bag.remove("scarf")
        sd "Before she can say anything else, he gives her the scarf. She unfolds it under the arrivals lights: sea blue, like the photos she sends him."
        kl "Silk. You bought me silk in an airport. Either you love me or you feel guilty."
        kl "...I'm going to choose love. It's New Year."
        $ suspect(-1)
    return
