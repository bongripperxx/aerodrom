## Two of them in the same place, the first time it happens (once per pair). They talk to each other, and then
## to you. The timetables put Kiki and Simone in Duty Free early, Morgan and Kiki at the food court around eight,
## and Morgan and Simone in Duty Free around half nine. Called from two_here (script.rpy) before you pick one.
## Each scene works whether or not you've met them yet.

init 1 python:

    ## Who speaks: "Morgan" once you know her, "Woman in black" before.
    mm = Character("[duo_mo]", **name_tag("#b48cff"))
    km = Character("[duo_ki]", **name_tag("#ff8fd0"))
    sm = Character("[duo_si]", **name_tag("#f0a868"))

    def duo_names():
        """Names for the narration and who speaks, by whether you know them yet."""
        n = {}
        for w, hint in (("morgan", _("the woman in black")), ("kiki", _("the girl in pastel")), ("simone", _("the woman in the camel coat"))):
            name = WOMAN_NAMES[w] if known(w) else hint
            n[w] = name
            n[w.capitalize()] = name[0].upper() + name[1:]
        store.dn = n
        store.duo_mo = "Morgan" if known("morgan") else _("Woman in black")
        store.duo_ki = "Kiki" if known("kiki") else _("Pastel girl")
        store.duo_si = "Simone" if known("simone") else _("Woman in the camel coat")

default duo_mo = "Morgan"
default duo_ki = "Kiki"
default duo_si = "Simone"
default dn = {}


label duo_kiki_simone:
    $ duo_names()
    $ kn, Kn, sn, Sn = dn["kiki"], dn["Kiki"], dn["simone"], dn["Simone"]
    sd "Duty Free, the make-up counter. [Kn] is holding two lip glosses up to the light like she's choosing a wedding ring. Next to her, [sn] is testing a perfume on a paper strip, very much not involved."
    km "Excuse me. Sorry. You look like you know things. Pink or coral?"
    sm "Neither. You want the berry. Third row, second from the left."
    sd "A pause while she finds it, tries it on the back of her hand, and holds it next to her face in the mirror."
    km "...It's my exact colour. How did you DO that?"
    sm "I sell things to people for a living. Mostly things they didn't know they wanted."
    sd "Then they both turn and look at him, because he's standing right there holding a bottle of aftershave he has no intention of buying."
    km "Okay. Tiebreak. Random man. Berry: yes or no?"
    menu:
        "\"Berry. She's right.\"":
            sm "He agrees with me. He's clever."
            km "Traitor. ...She is right though."
            $ point("simone")
        "\"Whatever you like. It's your face.\"":
            km "Okay, that's actually the correct answer. Respect."
            sm "Diplomatic. Boring, but diplomatic."
            $ point("kiki")
        "\"You'd look good in anything.\" (smooth)":
            km "Ew. Cute, but ew."
            sm "Darling, that line went out with fax machines."
    sd "The berry gets bought. [Sn] pays for it before [kn] can find a card, and doesn't explain why."
    sm "Consider it marketing."
    km "I'm going to tag you. What's your handle?"
    sm "I don't have a handle. I have an assistant."
    $ spend(5)
    return


label duo_kiki_morgan:
    $ duo_names()
    $ kn, Kn, mn, Mn = dn["kiki"], dn["Kiki"], dn["morgan"], dn["Morgan"]
    sd "The food court. [Kn] is at the claw machine again, both hands flat on the glass. Leaning on the side of the machine, eating chips one at a time like they've personally disappointed her, is [mn]."
    km "Okay, he's moving left. He's moving LEFT. Why is he moving left?"
    mm "Because it's rigged. They all are. Like funerals."
    km "Funerals are rigged?"
    mm "Everyone gets the same ending. The rest is presentation."
    km "...That's so dark. I love it. Can I put you on my stream? You'd do numbers."
    mm "No."
    km "Just your hands, then. You have amazing hands. The rings."
    sd "A long pause."
    mm "...My hands can be on your stream."
    sd "They both notice him at the same time, which is worse than one of them noticing him."
    mm "You. Settle something. Is the claw machine a metaphor?"
    menu:
        "\"A metaphor for what?\"":
            mm "Good question. Most people just say yes."
            km "Wait, I want to know what it's a metaphor for!!"
            mm "Everything you want is behind glass, and the grip is loose on purpose."
            km "...Okay. I need a minute."
            $ point("morgan")
        "\"It's a claw machine.\"":
            km "THANK you. It's a claw machine. It's a fun box."
            mm "Fine. It's a fun box. That steals."
            $ point("kiki")
        "\"Everything's a metaphor if you're sad enough.\"":
            mm "Wow."
            km "Wow."
            mm "I'm keeping that. You can't have it back."
    sd "The claw comes up empty. Without a word, [mn] hands over her last chip as a consolation prize, and it's accepted like a medal."
    $ spend(5)
    return


label duo_morgan_simone:
    $ duo_names()
    $ mn, Mn, sn, Sn = dn["morgan"], dn["Morgan"], dn["simone"], dn["Simone"]
    sd "Duty Free, the perfume aisle. [Mn] is reading the back of a bottle with the face of someone reading a death certificate. Three bottles down, [sn] is doing the same thing with considerably more expertise."
    sm "That one smells like a hotel lobby that's had a breakdown."
    mm "I know. I was going to buy it for my sister."
    sm "Is she a hotel lobby?"
    mm "She's marrying a man who does triathlons."
    sm "Then yes. Buy it."
    sd "A laugh, short and surprised, from [mn]. [Sn] looks quietly pleased with herself."
    if "lipstick" in evidence:
        sd "Then [sn] turns, and looks at his collar, and takes her time about it."
        sm "Black. On the left side. Someone's been very thorough."
        mm "{dir}(not looking up from the bottle){/dir} He fell."
        sm "On what?"
        mm "A goth."
    if "perfume" in evidence:
        mm "And he smells like you. The smoke one. I noticed it earlier and I didn't say anything because I'm polite."
        sm "You're not polite."
        mm "No. I was saving it."
    sd "They both look at him. It's like being looked at by two very well-dressed customs officers."
    menu:
        "\"Don't look at me. I just carry things.\"":
            sm "He does. He's very good at it."
            mm "He's honest about it, at least. That's rarer than carrying."
            $ point("simone")
        "\"You two should be friends.\"":
            mm "We should not."
            sm "We absolutely should not."
            sd "They swap numbers anyway, briskly, like two spies who've agreed not to like each other."
        "Buy the hotel-lobby perfume for her sister (5 min)":
            mm "...You didn't have to do that."
            sm "He did, actually. It's good manners. Rare in an airport."
            $ point("morgan")
            $ point("simone")
            $ spend(5)
    $ spend(5)
    return
