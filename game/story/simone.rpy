## Simone Laurent, 29. Brand director for a champagne house, Martinican father, Parisian mother, sharp and in
## charge. Lies don't bother her; boring men do. Runway Bar (until 20:00) → Duty Free (19:00–21:30) →
## Aurora Lounge and its shower suite (from 20:30).

label simone_1:
    sd "The Runway Bar. She's at the end of the counter with a martini, a laptop, two phones and the camel coat folded over the next stool so nobody can sit there."
    th "The coat is the most efficient bouncer in the building."
    sd "He stands by the stool. She doesn't look up from her laptop."
    si_q "If you're going to talk to me, be interesting. You have one minute."
    menu:
        "\"Same flight. I've done the maths: the twelve-euro voucher buys exactly a third of that martini.\"":
            sd "She looks up. She picks the coat off the stool and drops it on her lap."
            si_q "Which third?"
            p "The olive."
            si_q "Sit down."
            $ point("simone")
        "\"Do you come here often?\"":
            si_q "Thirty seconds."
            p "...Sorry. Long day."
            si_q "Twenty. You're bleeding out."
            sd "But she moves the coat."
        "\"Smile, it's New Year's Eve!\"":
            sd "She smiles. It is the most frightening thing he has seen all day."
            si_q "Time's up."
            $ mistake("simone")
            if closed("simone"):
                return

    si "Simone."
    call show_profile("simone")
    si "I run launches for a champagne house. Tonight is the biggest one of my life. Three hundred guests on a rooftop in Lisbon, a DJ I had to fly in from Berlin, and a cellist on stilts. All of it starts at ten. Without me."
    si "My deputy is very good. That's the problem. If it goes well without me, I'm decorative."
    sd "She turns on the stool to face him. The bar light catches her freckles."
    si "So. Are you single?"
    menu:
        "\"I have a girlfriend. In Lisbon. I'm flying to her.\"":
            $ flags.add("simone_knows")
            si "Good. Then you won't fall in love with me. I hate it when they fall in love with me. It's so much admin."
            $ point("simone")
        "\"Does it matter?\"":
            si "Correct answer. It doesn't. Not to me."
            $ point("simone")
        "\"Very.\"":
            si "Mm. Everyone at an airport is lying about something. I'll find out what yours is."

    si "I'm going to Duty Free at seven to buy something I'll expense. You can carry it."
    p "Is that an invitation?"
    si "It's a job offer. The pay is terrible."
    $ set_stage("simone", 1)
    return


label simone_2:
    scene bg_duty_free with dissolve
    sd "Duty Free. Simone moves through it like she's inspecting troops. A shop assistant brings her three perfumes without being asked."
    si "Wrist."
    p "Sorry?"
    si "Give me your wrist."
    sd "She sprays one on his wrist, one on the inside of her own, one on a paper strip, then holds his wrist to her nose with her eyes closed."
    si "Choose. One of these is for me. Choose for me."
    menu:
        "The dark one: smoke, leather, oud":
            si "Hm."
            si "That's the one I'd have chosen. Don't let it go to your head."
            $ point("simone")
        "The fresh one: citrus, white flowers":
            si "That's the one you'd buy your girlfriend. Try again in another life."
        "The sweet one: vanilla and something pink":
            si "That's the one you'd buy your sister. No."

    sd "She pays for a bottle of the dark one, a magnum of her own company's champagne at an obscene markup, and a silk scarf she picks in four seconds. She hands him the bag."
    si "Carry this."
    sd "Behind the whisky pyramid, out of sight of the tills, she stops and turns. She puts the scarf around his neck and holds both ends."
    si "I'm going to kiss you now, unless you tell me not to."
    menu:
        "\"Don't tell me what you're going to do. Do it.\"":
            si "Ah. He has opinions."
            $ point("simone")
        "\"Please.\"":
            si "Polite. Mm."
        "\"Here? In front of the Toblerones?\"":
            si "The Toblerones have seen worse. Yes or no?"
            p "Yes."

    cg "She pulls him down by the scarf. She kisses like she negotiates: she knows exactly what she wants, and she gets it, and she makes it feel like it was your idea."
    cg "His back against the whisky shelf, the bottles chiming behind him. Her hand on his chest, then inside his jacket. The smoke-and-leather perfume on her neck, on his wrist, on his collar, everywhere."
    sd "A security guard coughs at the end of the aisle. Simone doesn't let go of the scarf."
    si "We're browsing."
    guard "Of course, madam."
    $ mark("perfume")
    sd "She takes a card from her coat pocket. AURORA LOUNGE · GUEST PASS · VALID 31/12."
    si "The lounge has shower suites. Big ones, with doors that lock and towels you could live in. From half past eight. Bring the champagne. Don't drop it."
    $ set_stage("simone", 2)
    th "On the map, the Aurora Lounge is open to me now."
    return


label simone_3:
    scene bg_lounge with dissolve
    sd "The Aurora Lounge. A gas fire, low teal sofas, men on the phone to their lawyers. Simone by the fire with two glasses, her heels kicked off under the table."
    si "You brought it. Unbroken. You're very promotable."
    sd "She opens the magnum herself, with a sabre-smooth twist that makes the bottle sigh instead of pop."
    si "Here's how this works. I tell you what I want, in words. You tell me what you want, in words. If I say stop, you stop. If you say stop, I stop. No one is sulky about it after."
    si "So. In words."
    menu:
        "\"I want you. Right now, all of you, in that shower.\"":
            si "Good. Clear. I love a clear brief."
            $ point("simone")
        "\"I want whatever you want.\"":
            si "That's not words, that's a shrug. Try again."
            p "I want you."
            si "Better."
    sd "She picks up the champagne, the two glasses, and the shower key card, and walks off without checking whether he's following."
    scene bg_lounge_shower with dissolve
    call klara_interrupt("simone")

    cg "Steam. A shower the size of his kitchen, a rain head that sounds like a summer storm, the champagne on the marble ledge with its foil off."
    cg "Her curls going wild in the steam. Her hand flat on the glass wall, then on his, holding it there. She tells him exactly what she wants, in words, and he listens."
    cg "His name, said low and very, very clear, the way she said 'I am the party' to the gate agent at 17:40. It's a different sentence. It's the same voice."
    cg "After. Wrapped in two of the towels you could live in, on the bench, passing the bottle back and forth. Her phone buzzes on the ledge every thirty seconds and she ignores it, which he suspects is the biggest compliment she has."

    si "Thirty-nine minutes. I've sat through board meetings that achieved less."
    sd "She does her face in the mirror in four minutes flat, and it's perfect. He can't even find his socks."
    si "You smell like me now. Everywhere. You should do something about that before your girlfriend does."
    $ mark("perfume")
    $ set_stage("simone", 3)
    return


label simone_chat_0:
    sd "Simone, at the gate, on two phones at once, running a party in another country by sheer force of will."
    si "Oh, it's you. You had a minute at the bar. You didn't use it."
    return

label simone_chat_1:
    if here == "bar":
        sd "Simone, at the bar, on a call, in French, very calm, destroying someone."
        si "{dir}(covering the phone){/dir} Seven. Duty Free. You're carrying things."
    else:
        si "You're following me."
        p "I was here first."
        si "Nobody's ever here first. I'll allow it."
    return

label simone_chat_2:
    if here == "duty_free":
        si "You smell like the dark one. Good. Half eight. Lounge. Champagne."
    else:
        si "Have you got the guest pass? Don't lose the guest pass. I'm not doing the speech twice."
    return

label simone_chat_3:
    sd "Simone, at the gate, perfectly composed, reading an email with one eyebrow up."
    si "Don't sit next to me. Sit two seats away and look at your phone. We're strangers. It's sexier."
    return

label simone_closed:
    sd "Simone looks at him the way she looked at the gate agent at 17:40."
    si "No."
    $ spend(5)
    return

label simone_not_tonight:
    si "You're sweet. You're not my type. Go and carry someone else's bag."
    return

label stay_simone:
    scene bg_lounge with fade
    play sound "audio/sfx/ping.ogg"
    pa "This is the final call for AW 318 to Lisbon. Gate B12 is now closing."
    si "That was us."
    p "That was us."
    si "Three hundred guests. A cellist on stilts. And I'm in a lounge in a towel with a man who sells software to dentists."
    si "...My deputy is going to be insufferable."
    $ clock = 24 * 60
    sd "Midnight. The lounge staff hand out paper crowns. Through the big windows, fireworks over the city, small and far away. Simone opens the second bottle."
    si "Happy New Year. Don't fall in love with me."
    p "Happy New Year. I'll try."
    play sound "audio/sfx/ringtone.ogg"
    th "My phone. Klara, at midnight, from a rooftop in Lisbon."
    menu:
        "Answer, and tell her the truth.":
            stop sound
            kl "Happy New Year! You're— wait, that's not a plane noise. Where are you?"
            p "Klara. I missed it. I missed it on purpose. And I have to tell you why, and it's not only tonight."
            sd "He tells her. Simone stands at the window with her back to him, giving him the only privacy the room has."
            kl "I was going to ask you to move to Lisbon. Happy New Year, [player_name]."
            sd "She hangs up."
            $ unlock_ending("clean_break")
        "Let it ring.":
            si "Answer it or turn it off. I don't like phones that ring at parties."
            sd "He turns it off."
            stop sound
    $ unlock_ending("stay_simone")
    jump game_end
