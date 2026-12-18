## Simone Laurent, 29. Brand director for a champagne house, Martinican father, Parisian mother, sharp and in
## charge. Lies don't bother her; boring men do. She moves between the Runway Bar, the Aurora Lounge and Duty
## Free (SCHEDULES in state.rpy). You can meet her anywhere but the lounge; the kiss happens in Duty Free (from
## 19:00) once she's close enough to you (KISS_NEED); then she texts you a time in the Aurora Lounge, and its
## champagne store, which her house stocks (SEX_NEED).
##
## How to talk to her: be bold, be clear, surprise her. Smooth lines bore her (no harm, no point). Anything that
## sounds like a man asking permission to have an opinion, or hedging, cools her (cool()); telling her to smile
## is a mistake. Most answers change nothing: they're there so you're always in the conversation.
## (good=True) marks the answer she likes best; the automated tests use it.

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
    menu:
        "Move the coat along one place, carefully, and stand where it was." (good=True):
            $ point("simone", 3)
            sd "He lifts the coat, folds it once along the seam, and lays it down one place further on. She looks at the coat. Then at him. Then back at her laptop."
            si_q "Bold. Possibly stupid. We'll see which."
        "Stand next to the coat.":
            $ point("simone", 1)
            sd "He stands next to the coat. She doesn't look up from her laptop."
        "\"Is this seat taken?\"":
            $ point("simone", 0)
            si_q "By a coat that cost more than your car. Yes."
    si_q "If you're going to talk to me, be interesting. You have one minute."
    menu:
        "\"Same flight. I've done the maths: the twelve-euro voucher buys exactly a third of [si_thing].\"" (good=True):
            $ point("simone", 3)
            sd "She looks up. She picks up the coat and drops it over her arm."
            si_q "Which third?"
            p "[si_bit]"
            si_q "Sit down."
        "\"I'm going to need more than a minute.\"":
            $ point("simone", 2)
            si_q "Everyone does. Nobody gets it. Fifty seconds."
            p "Same flight. Lisbon. Six hours of this."
            si_q "That's not interesting, that's a weather report. But you said it like you meant it. Sit."
        "\"Do you come here often?\"":
            $ point("simone", 0)
            si_q "Thirty seconds."
            p "...Sorry. Long day."
            si_q "Twenty. You're bleeding out."
            sd "But she moves the coat."
        "\"Smile, it's New Year's Eve!\"":
            $ point("simone", 0)
            sd "She smiles. It is the most frightening thing he has seen all day."
            si_q "Time's up."
            $ mistake("simone")
            if closed("simone"):
                return

    si "Simone."
    call show_profile("simone")
    si "I run launches for a champagne house. Tonight is the biggest one of my life. Three hundred guests on a rooftop in Lisbon, a DJ I had to fly in from Berlin, and a cellist on stilts. All of it starts at ten. Without me."
    menu:
        "\"A cellist on stilts. Why?\"" (good=True):
            $ point("simone", 3)
            si "Because nobody has ever seen it before. A party needs one thing nobody's seen. That's the whole job."
        "\"Sounds like a lot of pressure.\"":
            $ point("simone", 1)
            si "Pressure is for tyres. This is just Tuesday, with a cello."
        "\"I'm sure it'll be fine without you.\"":
            $ point("simone", 2)
            si "That's exactly what I'm afraid of."
    si "You're on AW 318 as well. I saw you at the desk at 17:40. You were the only one who wasn't shouting. I respected that, briefly."
    menu:
        "\"Shouting doesn't make planes go.\"" (good=True):
            $ point("simone", 3)
            si "No. But it makes men feel like they're flying them. You didn't need to. Noted."
        "\"I was saving it for later.\"":
            $ point("simone", 2)
            si "Good. Pace yourself. It's a long night."
        "\"You noticed me?\" (smooth)":
            $ point("simone", 1)
            si "I notice everyone. It's a job skill. Don't frame it."
    si "My deputy, Céline, is very good. That's the problem. If it goes well without me, I'm decorative."
    menu:
        "\"You're not decorative.\"" (good=True):
            $ point("simone", 3)
            si "No. I'm load-bearing. Thank you for noticing."
        "\"Then fire her.\"":
            $ point("simone", 2)
            si "{dir}(a short laugh){/dir} I'd have to find her a better job first. I'm not a monster."
        "\"Decorative sounds restful.\"":
            $ point("simone", 1)
            si "Restful. God. Don't say that word near me."
    sd "She turns to face him. The light catches her freckles. Up close she smells of something smoky and expensive, and of gin."
    si "And you? Let me guess. Consultant. No. Something with a lanyard. Something you're slightly embarrassed by."
    menu:
        "\"Booking software. For dentists.\"" (good=True):
            $ point("simone", 3)
            si "Ha."
            sd "It's a real laugh, short and surprised, and she looks annoyed with herself for it."
            si "That's so boring it comes all the way round to being interesting. How much does a dentist pay you?"
            menu:
                "\"Forty-nine a month per chair.\"":
                    $ point("simone", 2)
                "\"Enough to fly economy on New Year's Eve.\"" (good=True):
                    $ point("simone", 3)
                    si "Ha. Honest. Per chair, I suppose. Dentists love a chair."
                "\"I'd rather not say. It's embarrassing.\"":
                    $ point("simone", 1)
                    si "Everything's embarrassing until it's a number. Forty-nine a month, I'd guess. Per chair."
            si "And how many chairs have you sold?"
            $ flags.add("simone_dentist")
            menu:
                "\"This year? About three thousand.\"" (good=True):
                    $ point("simone", 3)
                    si "{dir}(a pause, doing the maths){/dir} ...Fine. You can stay."
                "\"Enough.\"":
                    $ point("simone", 1)
                    si "'Enough' is what people say when it isn't. Fine. You can stay anyway."
                "\"Why, are you buying?\"":
                    $ point("simone", 2)
                    si "I have perfect teeth. I'm asking because I respect a number."
                    p "About three thousand chairs. This year."
                    si "{dir}(a pause, doing the maths){/dir} ...Fine. You can stay."
        "\"I'd rather hear about the cellist on stilts.\"":
            $ point("simone", 1)
            si "Everyone would. That's why I hired her."
            si "Nice try, though. You've just told me you're embarrassed by your job. I'll get it out of you later."
        "\"I'm whatever you need tonight.\" (smooth)":
            $ point("simone", 1)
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
        "Taste all three, slowly, and pick the left one" (good=True):
            $ point("simone", 3)
            sd "He tastes them one by one, like he's seen people do it in films. Bread, then something sharp, then something that tastes of a pear drop."
            p "The left one. It tastes like toast."
            si "{dir}(a long look){/dir} It does taste like toast. Most men say 'the most expensive one.' Correct."
            $ flags.add("simone_tasting")
        "Pick the middle one: it has the smallest bubbles":
            $ point("simone", 1)
            si "Bubbles. You've watched a documentary. Wrong, but it was a good guess."
            si "Small bubbles are a myth. Mostly. I'm not going to explain. I'm off duty."
        "\"They all taste like airport.\"":
            $ point("simone", 2)
            si "...That's actually the truest thing anyone's said to me today."
            si "But no. Mine doesn't taste like airport. Mine tastes like eleven million euros of marketing."
        "\"I don't know. Which one do you think?\"":
            $ point("simone", 0)
            si "I know which one it is. That's the point of a test. Don't hand me back my own question."

    if "simone_tasting" in flags:
        si "The secret, then. I hate champagne. I've hated it since I was nineteen. I drink martinis and I sell bubbles to people who think it means they're celebrating."
        menu:
            "\"That's a terrible secret for a champagne director.\"":
                $ point("simone", 2)
                si "That's why it's a secret."
            "\"I hate dentists.\"" (good=True):
                $ point("simone", 3)
                si "{dir}(she laughs, properly, before she can stop it){/dir} Oh, that's good. That's very good. We're both frauds. Cheers."
            "\"Your secret's safe with me.\"":
                $ point("simone", 1)
                si "I know. You don't know anyone I know. That's why I told you."
    si "So. Are you single?"
    menu:
        "\"I have a girlfriend. In Lisbon. I'm flying to her.\"" (good=True):
            $ point("simone", 3)
            $ flags.add("simone_knows")
            si "Good. Then you won't fall in love with me. I hate it when they fall in love with me. It's so much admin."
        "\"Does it matter?\"":
            $ point("simone", 2)
            si "Correct answer. It doesn't. Not to me."
        "\"Very.\"":
            $ point("simone", 1)
            si "Mm. Everyone at an airport is lying about something. I'll find out what yours is."
        "\"Um. It's... complicated?\"":
            $ point("simone", 0)
            si "Nothing's complicated. It's yes or no. You've just told me it's yes and you'd prefer it was no."

    sd "One of her phones lights up. CÉLINE. She looks at it for a second, then turns it over."
    si "She wants to know whether the cellist can wear sequins on stilts. I'm not answering. It'll make her braver."
    menu:
        "\"No sequins. One surprise per party.\"" (good=True):
            $ point("simone", 3)
            si "{dir}(a slow look){/dir} ...That's exactly what I was going to say. Do you work in events?"
            p "Dentists."
            si "Wasted. Completely wasted."
        "\"Let her have the sequins. It's New Year's.\"":
            $ point("simone", 2)
            si "Spoken like a man who's never paid for sequins."
        "\"Shouldn't you answer her?\"":
            $ point("simone", 0)
            si "I don't need a second deputy, thank you."
    si "Later I'm going to Duty Free to buy something I'll expense. I'll text you. You can carry it."
    menu:
        "\"Is that an invitation?\"":
            $ point("simone", 2)
            si "It's a job offer. The pay is terrible. The benefits are negotiable."
        "\"I'll carry it if I get to choose something.\"" (good=True):
            $ point("simone", 3)
            si "A man who negotiates. Fine. One thing. Under fifty euros. I'm not a charity."
            si "Consider it a job offer. The benefits are negotiable."
        "\"Sure, whatever you need.\"":
            $ point("simone", 1)
            si "Careful. Say that to me twice and I'll take you up on it, and you won't like the hours."
    $ set_stage("simone", 1)
    return


label simone_2:
    scene bg_duty_free with dissolve
    sd "Duty Free. Simone moves through it like she's inspecting troops. A shop assistant brings her three perfumes without being asked."
    $ shot("mid")
    si "Wrist."
    menu:
        "Hold out your wrist without a word." (good=True):
            $ point("simone", 3)
            si "Good. No questions. You'd be wasted in dentistry and wonderful in my office."
        "\"Sorry?\"":
            $ point("simone", 1)
            si "Give me your wrist."
        "\"Will it wash off?\"":
            $ point("simone", 2)
            si "Not tonight. That's rather the point."
    sd "She sprays one on his wrist, one on the inside of her own, one on a paper strip, then holds his wrist to her nose with her eyes closed."
    si "Choose. One of these is for me. Choose for me."
    menu:
        "The dark one: smoke, leather, oud" (good=True):
            $ point("simone", 3)
            si "Hm."
            si "That's the one I'd have chosen. Don't let it go to your head."
        "The fresh one: citrus, white flowers":
            $ point("simone", 1)
            si "That's the one you'd buy your girlfriend. Try again in another life."
        "The sweet one: vanilla and something pink":
            $ point("simone", 0)
            si "That's the one you'd buy your sister. No."
        "\"You know what you want. You choose.\"":
            $ point("simone", 0)
            si "I do know. I wanted to see if you did. Apparently not."

    sd "Her phone rings. CÉLINE. She answers it without breaking stride, and hands him a basket."
    si "{dir}(into the phone, in French, then English for his benefit){/dir} No. No sequins. The stilts are the spectacle, the sequins are a distraction. A good party has one surprise, not two."
    menu:
        "Listen in, shamelessly" (good=True):
            $ point("simone", 2)
            si "{dir}(covering the phone){/dir} You speak French?"
            p "I speak 'non.'"
            si "Good. That's the important one."
        "Hold the basket like it's very precious":
            $ point("simone", 1)
            si "{dir}(covering the phone){/dir} It's a basket. Don't cradle it."
        "Read the whisky labels, politely":
            $ point("simone", 1)
            th "Peat, smoke, sherry cask. I know nothing about whisky. I know a lot about pretending not to listen."
    si "{dir}(still on the phone, to him){/dir} Hold this."
    sd "She hands him the phone. Céline is still talking, very fast, in French."
    menu:
        "\"Bonsoir, Céline. Simone says no sequins.\"" (good=True):
            $ point("simone", 3)
            sd "Silence on the line. Then a delighted shriek, and a stream of French in which he catches the word 'qui.' Who."
            si "{dir}(taking the phone back){/dir} Nobody. A man carrying my basket. Yes, he's handsome. No, I'm not telling you anything. Goodbye."
            si "You've ruined my reputation. She'll tell the whole office I'm in an airport with a handsome man."
            menu:
                "\"Are you?\"":
                    $ point("simone", 2)
                    si "Clearly."
                "\"You said handsome.\"" (good=True):
                    $ point("simone", 3)
                    si "I said 'yes' to a question. It's not the same. Don't quote me, I'll deny it in two languages."
                "\"Sorry. I didn't mean to cause trouble.\"":
                    $ point("simone", 0)
                    si "Don't apologise for the best thing you've done all night."
        "Hold it at arm's length until she takes it back":
            $ point("simone", 0)
            si "Coward. Sensible, but a coward."
        "Hang up":
            $ point("simone", 2)
            si "...Did you just hang up on my deputy?"
            menu:
                "\"You looked like you wanted to.\"" (good=True):
                    $ point("simone", 3)
                "\"It was an accident.\"":
                    $ point("simone", 1)
                    si "It was not."
                    p "It was not."
            si "I did want to. That's not the point. The point is I decide when I hang up on people."
            sd "She looks at him for a long moment. Then the corner of her mouth moves."
            si "Don't do it again. It was very attractive."

    sd "She pays for a bottle of the dark perfume, a magnum of her own company's champagne at an obscene markup, and a silk scarf she picks in four seconds. She hands him the bag."
    si "Carry this. Don't swing it. That's six hundred euros of bubbles and a dead man's perfume."
    menu:
        "\"Dead man's?\"":
            $ point("simone", 2)
            si "The perfumer died last year. It's discontinued. When it's gone, it's gone. Like most good things."
        "Swing it, very slightly.":
            $ point("simone", 1)
            si "{dir}(without turning round){/dir} I saw that."
            si "The perfumer's dead, you know. Discontinued. When it's gone, it's gone. Like most good things. Including you, if you drop it."
        "\"What did you get me?\"" (good=True):
            $ point("simone", 3)
            si "Ha. Nothing. You're staff."
            sd "She looks at the bag in his hand, then at him. Then she takes a little bottle of the dark perfume off the shelf and drops it in his jacket pocket, and tells the till to add it to the bill."
            si "A dead man's perfume. Discontinued. When it's gone, it's gone. Like most good things."
    sd "Behind the whisky pyramid, out of sight of the tills, she stops and turns. She puts the scarf around his neck and holds both ends."
    si "Here are my terms. I don't do sweet. I don't do 'what are we.' I don't do texts at three in the morning about how you can't stop thinking about me."
    menu:
        "\"Good. Neither do I.\"" (good=True):
            $ point("simone", 3)
            si "Liar. You'd do all three. You've got a texter's thumbs. But you said it well."
        "\"What do you do, then?\"":
            $ point("simone", 2)
        "\"Can I at least text you at midnight?\"":
            $ point("simone", 1)
            si "You can. I won't read it till February."
    si "I do exactly what I want, and right now that's kissing you, unless you tell me not to."
    menu:
        "\"Don't tell me what you're going to do. Do it.\"" (good=True):
            $ point("simone", 3)
            si "Ah. He has opinions."
        "\"Please.\"":
            $ point("simone", 1)
            si "Polite. Mm."
        "\"Here? In front of the Toblerones?\"":
            $ point("simone", 2)
            si "The Toblerones have seen worse. Yes or no?"
            p "Yes."
        "\"Are you sure? I mean, if you want to...\"":
            $ point("simone", 0)
            si "I just said I want to. Listen faster. Yes or no?"
            p "Yes."

    cg "She pulls him down by the scarf. She kisses like she negotiates: she knows exactly what she wants, and she gets it, and she makes it feel like it was your idea."
    menu:
        "Let her lead" (good=True):
            $ point("simone", 3)
            sd "He lets her. It feels, somehow, like it was his idea."
        "Kiss her back, harder":
            $ point("simone", 2)
            si "{dir}(a low laugh against his mouth){/dir} There you are."
        "Hold her by the waist":
            $ point("simone", 2)
            sd "Her coat is cashmere. Under it she's warm, and very still, and then not still at all."
    cg "His back against the whisky shelf, the bottles chiming behind him. Her hand on his chest, then inside his jacket. The smoke-and-leather perfume on her neck, on his wrist, on his collar, everywhere."
    cg "She bites his lower lip, very lightly, and then pulls back exactly one centimetre, and waits, to see if he'll follow. He follows."
    menu:
        "Make her come back to you this time" (good=True):
            $ point("simone", 3)
            sd "For a second, neither of them moves. Then she does. She looks furious about it, and delighted."
        "Bite back, gently":
            $ point("simone", 2)
            si "{dir}(a breath){/dir} Careful. I bill by the minute."
    sd "The shop assistant coughs at the end of the aisle. Simone doesn't let go of the scarf."
    si "We're browsing."
    sd "The assistant decides, visibly, that the whisky aisle is not her department tonight."
    $ mark("perfume")
    menu:
        "Pull her back by the scarf this time." (good=True):
            $ point("simone", 3)
            sd "For one second she looks genuinely surprised. Then she lets him, and the whisky shelf chimes again."
            si "{dir}(against his mouth){/dir} Don't get used to driving."
        "\"Wow.\"":
            $ point("simone", 2)
            si "Yes. I know."
        "\"Was that okay?\"":
            $ point("simone", 0)
            si "Don't ask me to mark you. You'll know."
    sd "She takes a card from her coat pocket. AURORA LOUNGE · GUEST PASS · VALID 31/12."
    si "The Aurora Lounge pours my champagne. Every bottle in that place came from my house. Which means the lounge manager owes me favours, and the champagne store behind the bar has a key."
    menu:
        "\"Is this a business proposal?\"" (good=True):
            $ point("simone", 3)
            si "Everything is. This one has better terms."
        "\"You have keys to everything.\"":
            $ point("simone", 2)
            si "Not everything. Just the things that matter."
        "\"A champagne store. Romantic.\"":
            $ point("simone", 1)
            si "Cold, dark and full of my name. Extremely romantic."
    si "It's cold in there. It's dark. Nobody goes in until a quarter to midnight, when they need the bottles for the toast."
    si "I'll text you when. Bring the magnum. Don't drop it."
    menu:
        "\"I'll be there.\"" (good=True):
            $ point("simone", 3)
            si "I know. I don't invite people who won't."
        "\"What if I'm busy?\"":
            $ point("simone", 2)
            si "Then you'll have been busy, and I'll have had a magnum. One of us wins."
        "\"I'll try.\"":
            $ point("simone", 0)
            si "Don't try. Trying is for gyms. Come or don't."
    $ set_stage("simone", 2)
    th "On the map, the Aurora Lounge is open to me now."
    return


label simone_3:
    scene bg_lounge with dissolve
    sd "The Aurora Lounge. A gas fire, low teal sofas, men on the phone to their lawyers. Simone by the fire with two glasses, her heels kicked off under the table."
    $ shot("mid")
    si "You brought it. Unbroken. You're very promotable."
    if "loved_gift_simone" in flags:
        sd "Under the table, next to the heels, the grey airport slippers. On her feet. She sees him see them."
        si "Not one word."
    if rdv_tries["simone"] >= 2:
        si "Late the first time, on time the second. That's called a learning curve. I've promoted people for less."
    menu:
        "\"I want a raise.\"" (good=True):
            $ point("simone", 3)
            si "Everyone wants a raise. Sit down and we'll discuss your performance."
        "Put the magnum on the table, label towards her.":
            $ point("simone", 2)
            si "Label out. Somebody trained you. Or you watch the same documentaries as me."
        "\"It was heavy.\"":
            $ point("simone", 1)
            si "It's a magnum. It's supposed to be heavy. Everything worth having is."
    sd "She doesn't open the magnum. She takes it from him and puts it on the table between them, like a chess piece."
    si "Sit for a minute. I don't do anything in a hurry except airports."
    sd "He sits. On the screen above the fire, the New Year's countdown from Dubai. Somebody in the corner is crying quietly into a free croissant."
    menu:
        "Take the crying man a napkin" (good=True):
            $ point("simone", 3)
            sd "He takes the man a napkin. The man takes it without looking up. Simone watches all of it, says nothing, and doesn't stop watching."
        "Watch the countdown from Dubai":
            $ point("simone", 2)
            si "Dubai. They're in next year already. Show-offs."
        "\"Someone's having a worse night than us.\"":
            $ point("simone", 1)
            si "Everyone is having a worse night than me. I make sure of it."
    si "Do you know what my father did? He cut sugar cane in Martinique until he was nineteen. Then he went to Paris with one suitcase and a cousin's address and became a sommelier."
    menu:
        "\"From cane fields to wine lists. That's a launch.\"" (good=True):
            $ point("simone", 3)
            si "{dir}(a short laugh){/dir} It was. He'd have liked you for saying it like that."
        "\"Tell me about him.\"":
            $ point("simone", 2)
        "\"That's impressive.\"":
            $ point("simone", 1)
            si "It's not impressive. It's just what he did."
    si "He used to say: the bottle doesn't care who opens it. Only the people watching do."
    si "Everybody in this room thinks I was born in that coat. I bought it with my first bonus. I cried in the shop."
    menu:
        "\"I'd like to have met him.\"" (good=True):
            $ point("simone", 3)
            si "He'd have hated you. Then he'd have opened something very old and talked at you for four hours, and liked you."
            si "He died in March. That's why tonight matters. I'm sorry, that's not sexy. Forget I said it."
            menu:
                "\"I'm not going to forget it.\"" (good=True):
                    $ point("simone", 3)
                    si "...No. I can see that. Fine."
                "Take her hand, and say nothing.":
                    $ point("simone", 2)
                    sd "She lets him. She looks at the fire for a long time, and doesn't take her hand back."
                "\"Okay. Forgotten.\"":
                    $ point("simone", 1)
                    si "Good. Thank you."
                    sd "She means it. It's still a little colder by the fire."
        "\"You'd never know.\" (smooth)":
            $ point("simone", 1)
            si "That's the point. That's the whole point of me."
            sd "She says it lightly, and drinks, and looks at the fire instead of him."
        "\"Why are you telling me?\"":
            $ point("simone", 2)
            si "Because you're a stranger in an airport, and I'll never see you again, and it's New Year's Eve, and I wanted to tell someone."
            si "Don't make it into something."

    sd "A man in a dark suit with a lounge badge, PAULO · MANAGER, crosses the room, bows very slightly to Simone, and puts a heavy brass key on the table next to the magnum. He leaves without a word."
    si "Here's how this works. I tell you what I want, in words. You tell me what you want, in words. If I say stop, you stop. If you say stop, I stop. No one is sulky about it after."
    si "So. In words."
    menu:
        "\"I want you. Right now. All of you, in that cold dark room.\"" (good=True):
            $ point("simone", 3)
            si "Good. Clear. I love a clear brief."
        "\"I want you. And I'll stop the second you say so.\"":
            $ point("simone", 2)
            si "Good. Both halves. Most men only remember one."
        "\"I want whatever you want.\"":
            $ point("simone", 0)
            si "That's not words, that's a shrug. Try again."
            p "I want you."
            si "Better."
    sd "She picks up the magnum, the two glasses, and the brass key, and walks behind the bar, through a door marked STAFF ONLY, without checking whether he's following."
    menu:
        "Follow her without a word" (good=True):
            $ point("simone", 3)
            th "She didn't check. She didn't need to."
        "Follow her, carrying the glasses":
            $ point("simone", 2)
            si "{dir}(without turning round){/dir} Don't drop the glasses. They're older than you."
        "Glance at Paulo first":
            $ point("simone", 1)
            sd "Paulo is suddenly very interested in a napkin."
    scene bg_lounge_cellar with dissolve
    sd "The champagne store. A long cold room under a single bulb, racks to the ceiling, crates stamped with her house's name. Their breath shows. Somewhere a compressor hums."
    $ shot("mid")
    si "Eight degrees. It's the right temperature for champagne. It's the wrong temperature for everything else. You'll have to keep me warm."
    menu:
        "Take off your jacket and put it round her shoulders.":
            $ point("simone", 2)
            si "Gallant. I'll give it back. Eventually."
        "\"Then come here.\"" (good=True):
            $ point("simone", 3)
            sd "She does. She doesn't say anything clever. It's the first time."
        "\"We could go somewhere warmer?\"":
            $ point("simone", 1)
            si "We could. We won't. Warm is for amateurs."
    call klara_interrupt("simone")

    cg "She opens the magnum herself with a sabre-smooth twist that makes the bottle sigh instead of pop, and drinks from it, and then kisses him with the cold still in her mouth."
    menu:
        "Kiss her again, to warm her up" (good=True):
            $ point("simone", 3)
            si "Better. Again."
        "Drink from the bottle too":
            $ point("simone", 2)
            si "From the bottle. Like a peasant. Good."
    cg "The camel coat goes down on a stack of crates. Her curls coming loose, her breath clouding in the light of the bulb. She tells him exactly what she wants, in words, and he listens."
    menu:
        "Do exactly that" (good=True):
            $ point("simone", 3)
            si "Yes. Exactly. You listen. It's very rare in a man."
        "\"Say it again.\"":
            $ point("simone", 2)
            si "{dir}(slower){/dir} You heard me the first time. You just wanted to hear it again."
    cg "His name, said low and very, very clear, the way she said 'I am the party' to the gate agent at 17:40. It's a different sentence. It's the same voice."
    menu:
        "Say hers back":
            si "{dir}(very low){/dir} Again."
        "Hold her through it":
            sd "She holds on to his shoulders like the floor is tilting. It isn't. Probably."
    call guard_round("simone")
    cg "After. Wrapped together in the camel coat on the crates, passing the magnum back and forth. Her phone buzzes in the pocket every thirty seconds and she ignores it, which he suspects is the biggest compliment she has."

    si "Thirty-nine minutes. I've sat through board meetings that achieved less."
    menu:
        "\"I'd like to see the minutes.\"" (good=True):
            $ point("simone", 3)
            si "{dir}(a real laugh, into the coat){/dir} Oh, you're dangerous. Item one: the client was satisfied."
        "\"Was it good for you?\"":
            $ point("simone", 0)
            si "Don't ask me that. You were there."
        "\"Same time next year?\"":
            $ point("simone", 2)
            si "Don't push it. ...Ask me again in February."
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
        menu:
            "\"I was here first.\"" (good=True):
                $ point("simone", 3)
                si "Nobody's ever here first. I'll allow it."
            "\"Maybe I am.\"":
                $ point("simone", 2)
                si "Then do it better. You're very visible."
            "\"Sorry, I'll sit somewhere else.\"":
                $ point("simone", 0)
                si "Don't. Sit. Never apologise for a chair."
    elif "simone_c1a" not in flags:
        $ flags.add("simone_c1a")
        sd "Simone, on a call, in French, very calm, destroying someone."
        si "{dir}(covering the phone){/dir} Duty Free, later. I'll text you. You're carrying things."
        si "{dir}(into the phone){/dir} Non. Non. Céline, if the DJ wants more money he can play the cello."
        menu:
            "Mouth \"tell him no\" at her." (good=True):
                $ point("simone", 3)
                sd "She points at him, and nods, and says something in French that is definitely 'no.'"
            "Wait politely until she's done.":
                $ point("simone", 2)
                sd "She holds up one finger. Then two. Then she hangs up and looks at him like he's the next meeting."
                si "Thank you for waiting. Most men can't."
            "Leave her to it.":
                $ point("simone", 1)
                pass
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
                $ point("simone", 2)
                si "Liar. Nice liar. Sit down for five minutes, then."
            "\"Is the great Simone feeling sorry for herself?\"" (good=True):
                $ point("simone", 3)
                si "For exactly forty seconds. Then I'll go back to being great. Don't tell anyone."
            "\"It'll be okay. I'm sure the party will be great.\"":
                $ point("simone", 0)
                si "I don't need comforting. I need a plane."
    else:
        si "Everyone in this airport thinks I'm sad because I'm alone. I'm not sad, I'm strategic. Keep your phone on."
        menu:
            "\"It's on. It's always on.\"":
                $ point("simone", 2)
                si "Good. Mine isn't. That's how you know which of us is in charge."
            "\"Strategic about what?\"" (good=True):
                $ point("simone", 3)
                si "About you, obviously. Keep up."
    return

label simone_chat_2:
    if "simone_locked" in flags:
        if "simone_locked_said" not in flags:
            $ flags.add("simone_locked_said")
            sd "Simone looks at him over her glass for a long moment."
            si "Paulo says the store is locked and there's a man on a list. He described the man. It was you, but taller."
            si "So. The plane. I hear the lavatories are tiny. I like a challenge."
        else:
            sd "Simone raises her glass at him, an inch, and drinks."
        return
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
                $ point("simone", 1)
                si "Don't apologise. Apologies are for people who plan to do it again. Just turn up."
            "\"Something came up. It won't happen again.\"" (good=True):
                $ point("simone", 3)
                si "Good. A clear answer. You get one more. It's on your phone."
            "\"I thought you'd wait longer.\" (bold)":
                $ point("simone", 2)
                si "Ha. Nobody has ever said that to my face."
                si "That's almost charming. Almost. The new time's on your phone."
        return
    if here == "gate_b12":
        si "Have you got the guest pass? Don't lose the guest pass. I'm not doing the speech twice."
        menu:
            "Hold it up between two fingers." (good=True):
                $ point("simone", 3)
                si "Good. Put it away before someone steals it. There are animals in this airport."
            "\"I think so...\" Pat your pockets.":
                $ point("simone", 0)
                si "You 'think so.' Find it. I'll wait. I won't wait long."
    elif "simone_c2a" not in flags:
        $ flags.add("simone_c2a")
        si "You smell like the dark one. Good. Check your phone. The lounge. The magnum."
        si "And don't come early. Early is a kind of begging."
        menu:
            "\"And late?\"" (good=True):
                $ point("simone", 3)
                si "Late is a kind of resignation letter. Be exactly on time. It's very rare, and very attractive."
            "\"I'll be exactly on time.\"":
                $ point("simone", 2)
                si "Good. That's very rare. And very attractive. Don't let it go to your head."
            "\"I wasn't going to beg.\"":
                $ point("simone", 1)
                si "Everyone says that. Then they come early."
    elif "simone_c2b" not in flags:
        $ flags.add("simone_c2b")
        sd "Simone is testing lipsticks from her bag on the back of her hand, a row of red stripes like a bar chart."
        si "Which one? Quickly. Don't think."
        menu:
            "Point at the darkest" (good=True):
                $ point("simone", 3)
                si "Correct. You're getting good at this. It's worrying."
            "\"The one you're wearing.\"":
                $ point("simone", 2)
                si "Clever. Cowardly, but clever."
            "\"Um. They all look the same.\"":
                $ point("simone", 0)
                si "They are four completely different reds. You've disappointed me and the colour wheel."
    else:
        si "You've got the time. I said it once. I'm saying it twice. Don't make me say it three times, I'll start to sound keen."
    return

label simone_chat_3:
    if "simone_c3a" not in flags:
        $ flags.add("simone_c3a")
        sd "Simone, perfectly composed, reading an email with one eyebrow up."
        si "Don't sit next to me. Sit two seats away and look at your phone. We're strangers. It's sexier."
        menu:
            "Sit two seats away. Text her: \"Do I know you?\"" (good=True):
                $ point("simone", 3)
                sd "Her phone buzzes. She reads it. She doesn't smile, at all, very carefully."
            "Sit right next to her anyway.":
                $ point("simone", 2)
                si "Disobedient. Mm. Stay, then."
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
    menu:
        "\"That was us.\"":
            pass
        "\"Do you regret it?\"":
            si "Ask me in an hour. No. Ask me never."
        "Pour her a glass":
            si "Thank you. Somebody has to work tonight."
    si "Three hundred guests. A cellist on stilts. And I'm in a lounge with frost in my hair and a man who sells software to dentists."
    si "...My deputy is going to be insufferable."
    menu:
        "\"Let her be.\"":
            si "Easy for you to say. You haven't met her. She does a voice."
        "\"Call her. Wish her luck.\"":
            sd "A pause. Then she does, in French, briskly, and hangs up before Céline can say a word."
            si "There. Now she's insufferable and confused."
    $ clock = 24 * 60
    sd "Midnight. Paulo's staff come out of the champagne store with the bottles for the toast, and very carefully do not look at either of them. The lounge staff hand out paper crowns. Through the big windows, fireworks over the city, small and far away. Simone opens the second bottle."
    si "Happy New Year. Don't fall in love with me."
    menu:
        "\"Happy New Year. I'll try.\"":
            pass
        "\"Too late?\"":
            si "Then keep it quiet. I have a reputation."
        "Put a paper crown on her":
            si "{dir}(she lets him){/dir} If anyone takes a photo, you're dead."
    play sound "audio/sfx/ringtone.ogg"
    th "My phone. Klara, at midnight, from a rooftop in Lisbon."
    menu:
        "Answer, and tell her the truth.":
            $ point("simone", 1)
            stop sound
            kl "Happy New Year! You're— wait, that's not a plane noise. Where are you?"
            p "Klara. I missed it. I missed it on purpose. And I have to tell you why, and it's not only tonight."
            sd "He tells her. Simone stands at the window with her back to him, giving him the only privacy the room has."
            kl "I was going to ask you to move to Lisbon. Happy New Year, [player_name]."
            sd "She hangs up."
            $ unlock_ending("clean_break")
        "Let it ring.":
            $ point("simone", 1)
            si "Answer it or turn it off. I don't like phones that ring at parties."
            sd "He turns it off."
            stop sound
    $ unlock_ending("stay_simone")
    jump game_end
