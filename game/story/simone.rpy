## Simone Laurent, 29. Brand director for a champagne house, Martinican father, Parisian mother, sharp and in
## charge. Lies don't bother her; boring men do. She moves between the Runway Bar, the Aurora Lounge and Duty
## Free (SCHEDULES in state.rpy). You can meet her anywhere but the lounge; the kiss happens in Duty Free (from
## 19:00); then she texts you a time in the Aurora Lounge, and its champagne store, which her house stocks.
##
## What she likes: confidence, a clear answer, being surprised. Bold works; smooth bores her; anything that
## sounds like a man asking permission to have an opinion costs you.

label simone_1:
    if here == "bar":
        sd "The Runway Bar. She's at the end of the counter with a martini, a laptop, two phones and the camel coat folded over the next stool so nobody can sit there."
        $ si_thing, si_bit = _("that martini"), _("The olive.")
    elif here == "duty_free":
        sd "Duty Free, the champagne wall. She's standing in front of a pyramid of gold bottles with a laptop open on the display case, two phones, and the camel coat over the trolley so nobody can come near."
        $ si_thing, si_bit = _("one of those bottles"), _("The cork.")
    else:
        sd "Gate B12. She has taken the end of a row of seats like it's an office: a laptop, two phones, and the camel coat folded over the next seat so nobody can sit there."
        $ si_thing, si_bit = _("a glass of what you sell"), _("The bubbles.")
    th "The coat is the most efficient bouncer in the building."
    sd "He stands next to the coat. She doesn't look up from her laptop."
    si_q "If you're going to talk to me, be interesting. You have one minute."
    menu:
        "\"Same flight. I've done the maths: the twelve-euro voucher buys exactly a third of [si_thing].\"":
            sd "She looks up. She picks up the coat and drops it over her arm."
            si_q "Which third?"
            p "[si_bit]"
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
    si "You're on AW 318 as well. I saw you at the desk at 17:40. You were the only one who wasn't shouting. I respected that, briefly."
    si "My deputy, Céline, is very good. That's the problem. If it goes well without me, I'm decorative."
    sd "She turns to face him. The light catches her freckles. Up close she smells of something smoky and expensive, and of gin."
    si "And you? Let me guess. Consultant. No. Something with a lanyard. Something you're slightly embarrassed by."
    menu:
        "\"Booking software. For dentists.\"":
            si "Ha."
            sd "It's a real laugh, short and surprised, and she looks annoyed with herself for it."
            si "That's so boring it comes all the way round to being interesting. How much does a dentist pay you?"
            p "Forty-nine a month per chair."
            si "And how many chairs have you sold?"
            p "This year? About three thousand."
            si "{dir}(a pause, doing the maths){/dir} ...Fine. You can stay."
            $ flags.add("simone_dentist")
            $ point("simone")
        "\"I'd rather hear about the cellist on stilts.\"":
            si "Everyone would. That's why I hired her."
            si "Nice try, though. You've just told me you're embarrassed by your job. I'll get it out of you later."
        "\"I'm whatever you need tonight.\" (smooth)":
            si "Oh, please. You sound like a hotel concierge."
            si "Try again when you've had a drink."

    if here == "bar":
        si "Deano. Two glasses of whatever you're calling champagne tonight. And one of the real thing. Don't tell me which is which."
        barman "{dir}(with deep weariness){/dir} Yes, madam."
        sd "Three flutes appear on the bar. She pushes them towards him."
    elif here == "duty_free":
        sd "There's a tasting stand at the end of the aisle, a bored student in a waistcoat behind it. Simone says three words to him in Portuguese. He lines up three plastic flutes, fills them, and leaves."
    else:
        sd "She takes three miniature bottles out of her bag, no labels, and three paper cups from the water fountain, and pours without spilling a drop."
    si "Blind tasting. One of these is champagne. Mine, actually, at a criminal markup. The others are not. Find it and I'll tell you a secret."
    menu:
        "Taste all three, slowly, and pick the left one":
            sd "He tastes them one by one, like he's seen people do it in films. Bread, then something sharp, then something that tastes of a pear drop."
            p "The left one. It tastes like toast."
            si "{dir}(a long look){/dir} It does taste like toast. Most men say 'the most expensive one.' Correct."
            $ flags.add("simone_tasting")
            $ point("simone")
        "Pick the middle one: it has the smallest bubbles":
            si "Bubbles. You've watched a documentary. Wrong, but it was a good guess."
            si "Small bubbles are a myth. Mostly. I'm not going to explain. I'm off duty."
        "\"They all taste like airport.\"":
            si "...That's actually the truest thing anyone's said to me today."
            si "But no. Mine doesn't taste like airport. Mine tastes like eleven million euros of marketing."

    if "simone_tasting" in flags:
        si "The secret, then. I hate champagne. I've hated it since I was nineteen. I drink martinis and I sell bubbles to people who think it means they're celebrating."
        p "That's a terrible secret for a champagne director."
        si "That's why it's a secret."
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

    sd "One of her phones lights up. CÉLINE. She looks at it for a second, then turns it over."
    si "She wants to know whether the cellist can wear sequins on stilts. I'm not answering. It'll make her braver."
    si "Later I'm going to Duty Free to buy something I'll expense. I'll text you. You can carry it."
    p "Is that an invitation?"
    si "It's a job offer. The pay is terrible. The benefits are negotiable."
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

    sd "Her phone rings. CÉLINE. She answers it without breaking stride, and hands him a basket."
    si "{dir}(into the phone, in French, then English for his benefit){/dir} No. No sequins. The stilts are the spectacle, the sequins are a distraction. A good party has one surprise, not two."
    si "{dir}(still on the phone, to him){/dir} Hold this."
    sd "She hands him the phone. Céline is still talking, very fast, in French."
    menu:
        "\"Bonsoir, Céline. Simone says no sequins.\"":
            sd "Silence on the line. Then a delighted shriek, and a stream of French in which he catches the word 'qui.' Who."
            si "{dir}(taking the phone back){/dir} Nobody. A man carrying my basket. Yes, he's handsome. No, I'm not telling you anything. Goodbye."
            si "You've ruined my reputation. She'll tell the whole office I'm in an airport with a handsome man."
            p "Are you?"
            si "Clearly."
            $ point("simone")
        "Hold it at arm's length until she takes it back":
            si "Coward. Sensible, but a coward."
        "Hang up":
            si "...Did you just hang up on my deputy?"
            p "You looked like you wanted to."
            si "I did want to. That's not the point. The point is I decide when I hang up on people."
            sd "She looks at him for a long moment. Then the corner of her mouth moves."
            si "Don't do it again. It was very attractive."

    sd "She pays for a bottle of the dark perfume, a magnum of her own company's champagne at an obscene markup, and a silk scarf she picks in four seconds. She hands him the bag."
    si "Carry this. Don't swing it. That's six hundred euros of bubbles and a dead man's perfume."
    p "Dead man's?"
    si "The perfumer died last year. It's discontinued. When it's gone, it's gone. Like most good things."
    sd "Behind the whisky pyramid, out of sight of the tills, she stops and turns. She puts the scarf around his neck and holds both ends."
    si "Here are my terms. I don't do sweet. I don't do 'what are we.' I don't do texts at three in the morning about how you can't stop thinking about me."
    si "I do exactly what I want, and right now that's kissing you, unless you tell me not to."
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
    cg "She bites his lower lip, very lightly, and then pulls back exactly one centimetre, and waits, to see if he'll follow. He follows."
    sd "The shop assistant coughs at the end of the aisle. Simone doesn't let go of the scarf."
    si "We're browsing."
    sd "The assistant decides, visibly, that the whisky aisle is not her department tonight."
    $ mark("perfume")
    sd "She takes a card from her coat pocket. AURORA LOUNGE · GUEST PASS · VALID 31/12."
    si "The Aurora Lounge pours my champagne. Every bottle in that place came from my house. Which means the lounge manager owes me favours, and the champagne store behind the bar has a key."
    si "It's cold in there. It's dark. Nobody goes in until a quarter to midnight, when they need the bottles for the toast."
    si "I'll text you when. Bring the magnum. Don't drop it."
    $ set_stage("simone", 2)
    th "On the map, the Aurora Lounge is open to me now."
    return


label simone_3:
    scene bg_lounge with dissolve
    sd "The Aurora Lounge. A gas fire, low teal sofas, men on the phone to their lawyers. Simone by the fire with two glasses, her heels kicked off under the table."
    si "You brought it. Unbroken. You're very promotable."
    if rdv_tries["simone"] >= 2:
        si "Late the first time, on time the second. That's called a learning curve. I've promoted people for less."
    sd "She doesn't open the magnum. She takes it from him and puts it on the table between them, like a chess piece."
    si "Sit for a minute. I don't do anything in a hurry except airports."
    sd "He sits. On the screen above the fire, the New Year's countdown from Dubai. Somebody in the corner is crying quietly into a free croissant."
    si "Do you know what my father did? He cut sugar cane in Martinique until he was nineteen. Then he went to Paris with one suitcase and a cousin's address and became a sommelier."
    si "He used to say: the bottle doesn't care who opens it. Only the people watching do."
    si "Everybody in this room thinks I was born in that coat. I bought it with my first bonus. I cried in the shop."
    menu:
        "\"I'd like to have met him.\"":
            si "He'd have hated you. Then he'd have opened something very old and talked at you for four hours, and liked you."
            si "He died in March. That's why tonight matters. I'm sorry, that's not sexy. Forget I said it."
            p "I'm not going to forget it."
            si "...No. I can see that. Fine."
            $ point("simone")
        "\"You'd never know.\" (smooth)":
            si "That's the point. That's the whole point of me."
            sd "She says it lightly, and drinks, and looks at the fire instead of him."
        "\"Why are you telling me?\"":
            si "Because you're a stranger in an airport, and I'll never see you again, and it's New Year's Eve, and I wanted to tell someone."
            si "Don't make it into something."

    sd "A man in a dark suit with a lounge badge, PAULO · MANAGER, crosses the room, bows very slightly to Simone, and puts a heavy brass key on the table next to the magnum. He leaves without a word."
    si "Here's how this works. I tell you what I want, in words. You tell me what you want, in words. If I say stop, you stop. If you say stop, I stop. No one is sulky about it after."
    si "So. In words."
    menu:
        "\"I want you. Right now. All of you, in that cold dark room.\"":
            si "Good. Clear. I love a clear brief."
            $ point("simone")
        "\"I want whatever you want.\"":
            si "That's not words, that's a shrug. Try again."
            p "I want you."
            si "Better."
    sd "She picks up the magnum, the two glasses, and the brass key, and walks behind the bar, through a door marked STAFF ONLY, without checking whether he's following."
    scene bg_lounge_cellar with dissolve
    sd "The champagne store. A long cold room under a single bulb, racks to the ceiling, crates stamped with her house's name. Their breath shows. Somewhere a compressor hums."
    si "Eight degrees. It's the right temperature for champagne. It's the wrong temperature for everything else. You'll have to keep me warm."
    call klara_interrupt("simone")

    cg "She opens the magnum herself with a sabre-smooth twist that makes the bottle sigh instead of pop, and drinks from it, and then kisses him with the cold still in her mouth."
    cg "The camel coat goes down on a stack of crates. Her curls coming loose, her breath clouding in the light of the bulb. She tells him exactly what she wants, in words, and he listens."
    cg "His name, said low and very, very clear, the way she said 'I am the party' to the gate agent at 17:40. It's a different sentence. It's the same voice."
    sd "Footsteps in the service corridor. A torch under the door. Simone puts her hand over his mouth and doesn't even look round."
    call guard_pass
    cg "After. Wrapped together in the camel coat on the crates, passing the magnum back and forth. Her phone buzzes in the pocket every thirty seconds and she ignores it, which he suspects is the biggest compliment she has."

    si "Thirty-nine minutes. I've sat through board meetings that achieved less."
    sd "She does her face in the dark screen of her phone in four minutes flat, and it's perfect. He can't even find his scarf. It's her scarf."
    si "You smell like me now. Everywhere. You should do something about that before your girlfriend does."
    si "And put two bottles back on that rack. Paulo counts."
    $ mark("perfume")
    $ set_stage("simone", 3)
    return


label simone_chat_0:
    sd "Simone, at the gate, on two phones at once, running a party in another country by sheer force of will."
    si "Oh, it's you. You had a minute at the bar. You didn't use it."
    si "Don't look so sad. Most people don't get the minute at all."
    return

label simone_chat_1:
    if here == "gate_b12":
        si "You're following me."
        p "I was here first."
        si "Nobody's ever here first. I'll allow it."
    elif "simone_c1a" not in flags:
        $ flags.add("simone_c1a")
        sd "Simone, on a call, in French, very calm, destroying someone."
        si "{dir}(covering the phone){/dir} Duty Free, later. I'll text you. You're carrying things."
        si "{dir}(into the phone){/dir} Non. Non. Céline, if the DJ wants more money he can play the cello."
    elif "simone_c1b" not in flags:
        $ flags.add("simone_c1b")
        sd "Simone has closed her laptop. She's looking out at the runway, chin on her hand."
        si "Do you ever think about how many people are in the air right now? Tonight. All going somewhere to be happy on time."
        if here == "bar":
            si "And us. Sitting in a bar called Runway, which is not a runway."
        else:
            si "And us. In an airport. Which is the opposite of somewhere."
        menu:
            "\"I'm happy enough here.\"":
                si "Liar. Nice liar. Sit down for five minutes, then."
            "\"Is the great Simone feeling sorry for herself?\"":
                si "For exactly forty seconds. Then I'll go back to being great. Don't tell anyone."
    else:
        si "Everyone in this airport thinks I'm sad because I'm alone. I'm not sad, I'm strategic. Keep your phone on."
    return

label simone_chat_2:
    if "simone_rdv_over" in flags:
        if "simone_over_said" not in flags:
            $ flags.add("simone_over_said")
            sd "Simone is on a call. She holds up one finger: wait. Then she finishes the call and looks at him like an invoice."
            si "You had two chances. I don't do three. It's not personal, it's policy."
            si "Céline opened the magnum, by the way. Over video. I watched. It was very moving."
        else:
            sd "Simone doesn't look up from her phone."
            si "Still no. But thank you for asking with your face."
        return
    if "simone_stood_up" in flags and "simone_stood_up_said" not in flags:
        $ flags.add("simone_stood_up_said")
        sd "Simone is on her phone. She lets him stand there for a full ten seconds before she looks up."
        si "I sat by a fire with a magnum and nobody to open it for. Do you know what that looks like? A widow in a perfume advert."
        menu:
            "\"You're right. I'm sorry.\"":
                si "Don't apologise. Apologies are for people who plan to do it again. Just turn up."
            "\"Something came up. It won't happen again.\"":
                si "Good. A clear answer. You get one more. It's on your phone."
                $ point("simone")
            "\"I thought you'd wait longer.\" (bold)":
                si "Ha. Nobody has ever said that to my face."
                si "That's almost charming. Almost. The new time's on your phone."
                $ point("simone")
        return
    if here == "gate_b12":
        si "Have you got the guest pass? Don't lose the guest pass. I'm not doing the speech twice."
    elif "simone_c2a" not in flags:
        $ flags.add("simone_c2a")
        si "You smell like the dark one. Good. Check your phone. The lounge. The magnum."
        si "And don't come early. Early is a kind of begging."
    elif "simone_c2b" not in flags:
        $ flags.add("simone_c2b")
        sd "Simone is testing lipsticks from her bag on the back of her hand, a row of red stripes like a bar chart."
        si "Which one? Quickly. Don't think."
        menu:
            "Point at the darkest":
                si "Correct. You're getting good at this. It's worrying."
            "\"The one you're wearing.\"":
                si "Clever. Cowardly, but clever."
    else:
        si "You've got the time. I said it once. I'm saying it twice. Don't make me say it three times, I'll start to sound keen."
    return

label simone_chat_3:
    if "simone_c3a" not in flags:
        $ flags.add("simone_c3a")
        sd "Simone, perfectly composed, reading an email with one eyebrow up."
        si "Don't sit next to me. Sit two seats away and look at your phone. We're strangers. It's sexier."
    else:
        sd "Two seats away, Simone doesn't look up from her phone. Her foot, in its heel, touches his ankle under the seats, once, and goes back."
        si "Céline sent a video. The cellist on stilts. It's going very well without me. I've decided I don't mind."
    return

label simone_closed:
    sd "Simone looks at him the way she looked at the gate agent at 17:40."
    si "No."
    $ spend(5)
    return

label simone_not_tonight:
    si "You're sweet. You're not my type. Go and carry someone else's bag."
    si "Don't take it personally. I'm not anyone's type, really. I'm a format."
    return

label stay_simone:
    scene bg_lounge with fade
    play sound "audio/sfx/ping.ogg"
    pa "This is the final call for AW 318 to Lisbon. Gate B12 is now closing."
    si "That was us."
    p "That was us."
    si "Three hundred guests. A cellist on stilts. And I'm in a lounge with frost in my hair and a man who sells software to dentists."
    si "...My deputy is going to be insufferable."
    $ clock = 24 * 60
    sd "Midnight. Paulo's staff come out of the champagne store with the bottles for the toast, and very carefully do not look at either of them. The lounge staff hand out paper crowns. Through the big windows, fireworks over the city, small and far away. Simone opens the second bottle."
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
