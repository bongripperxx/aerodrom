## The live texts (systems/livephone.rpy): Klara and the women texting while you're busy, a few of them at
## the same time (the wrong-chat traps), and Klara checking the stories you told her.
##
## Each entry: id, when (from, to on the game clock), and parts: one chat each, arriving a few seconds apart.
## A part: who, msgs (her lines), replies (t = your line; pts = her flirt meter for a woman; sus = Klara's
## suspicion; fact = what you've told Klara, for Notes; check = must match what you told her before;
## back = her answer; good = what the automated tests pick), ignore (left on seen), arrive (money, flag).
## needs: a Notes entry she asks about. if: a condition. The one that runs out soonest goes first.

init -2 python:

    def _txt(id, who, msgs, replies, ignore=None, arrive=None):
        return {"id": id, "who": who, "msgs": msgs, "replies": [dict(r) for r in replies],
                "ignore": ignore or {}, "arrive": arrive or {}}

    def _r(t, **kw):
        kw["t"] = t
        return kw

    def _live(id, when, *parts, **kw):
        e = {"id": id, "when": when, "parts": list(parts)}
        e.update(kw)
        return e

    HR = 60

## What you told Klara, as Notes shows it, and the short version she quotes back at you.
define LEDGER = {
    "plan": {
        "sleep": (_("Plan for the night: sleep at the gate"), _("you'd sleep at the gate")),
        "bar": (_("Plan for the night: one drink at a bar, thinking of her"), _("one drink at a bar")),
        },
    "dinner": {
        "tuna": (_("Dinner: a sad tuna sandwich, on the voucher"), _("a tuna sandwich")),
        "ramen": (_("Dinner: ramen at the food court"), _("ramen")),
        "nothing": (_("Dinner: nothing, saving yourself for her bacalhau"), _("you hadn't eaten")),
        },
    "company": {
        "nobody": (_("Company: nobody. Just you and the carpet"), _("nobody")),
        "couple": (_("Company: an old couple who bet on everything"), _("an old couple")),
        "stag": (_("Company: a stag party, led by a man called Gaz"), _("a stag party")),
        },
    "battery": {
        "low": (_("Battery: nearly dead, so don't worry if you go quiet"), _("your phone was dying")),
        "ok": (_("Battery: about half"), _("half")),
        "full": (_("Battery: full"), _("full")),
        },
    "laugh": {
        "woman": (_("The laugh on the call: a woman at the next table"), _("a woman at the next table")),
        "tv": (_("The laugh on the call: a comedy on the TV"), _("the TV")),
        },
    "where": {
        "gate": (_("Where you've been: at the gate"), _("the gate")),
        "exploring": (_("Where you've been: \"exploring the airport\""), _("exploring")),
        "later": (_("Where you've been: \"long story, tell you at midnight\""), _("a long story")),
        "coffee": (_("Where you've been: \"getting a coffee\""), _("getting a coffee")),
        },
    }
define LEDGER_MISMATCH = _("wait. earlier you said %s 🤨")

## A wrong chat: (whose chat it landed in, whose answer it was: "klara" or "woman"). %s is what you sent.
init -1 python:
    RECOVER = {
        ("klara", "woman"): {
            "say": _("\"%s\"\n?? 🤨 who is that for"),
            "replies": [
                _r(_("Wrong chat. The lads' group. They're idiots."), back=[_("since when do you have a lads' group. ok 🙄")], good=True),
                _r(_("It was for you. Obviously."), sus=1, back=[_("it really doesn't sound like it was for me.")]),
                _r(_("Autocorrect. My phone's possessed."), sus=2, back=[_("autocorrect wrote a whole sentence. sure.")]),
                ],
            "ignore": {"sus": 2, "back": [_("ok. we'll talk about it at arrivals.")]},
            },
        ("morgan", "klara"): {
            "say": _("\"%s\"\nWho is that for. Be precise."),
            "replies": [
                _r(_("Not you. I'm sorry."), pts=1, back=[_("Honest, at least. Noted. Underlined.")], good=True),
                _r(_("Wrong chat. Forget you saw it."), back=[_("I don't forget things. It's my worst quality.")]),
                _r(_("My sister. We're close."), pts=-1, back=[_("Lie to me in person next time. It's more interesting.")]),
                ],
            "ignore": {"cool": 1, "back": [_("Mm.")]},
            },
        ("morgan", "woman"): {
            "say": _("\"%s\"\nThat wasn't meant for me. I can tell. I can always tell."),
            "replies": [
                _r(_("No. It wasn't. Sorry."), pts=1, back=[_("Thank you for not pretending. Rare.")], good=True),
                _r(_("Jealous?"), back=[_("I work with the dead. I don't do jealous. I do patient.")]),
                _r(_("It was! Obviously!"), pts=-1, back=[_("It obviously wasn't. Don't.")]),
                ],
            "ignore": {"cool": 1, "back": [_("Mm.")]},
            },
        ("kiki", "klara"): {
            "say": _("\"%s\"\n?? 😳 who is that for"),
            "replies": [
                _r(_("My mum. I text my mum like that. It's embarrassing."), pts=1, back=[_("omg ur a mama's boy 🥺 that's actually so cute")], good=True),
                _r(_("Wrong chat! Long story."), back=[_("ok mysterious 👀 I'll allow it. this time")]),
                _r(_("Maybe it was for you."), pts=-1, back=[_("we met like two hours ago?? 😭 slow DOWN")]),
                ],
            "ignore": {"cool": 1, "back": [_("...ok then 🥲")]},
            },
        ("kiki", "woman"): {
            "say": _("\"%s\"\nwait. that's not for me is it 🥲"),
            "replies": [
                _r(_("It is now. You're funnier anyway."), pts=1, back=[_("...ok that's smooth. I'm mad. but that's smooth 😳")], good=True),
                _r(_("Busted. Sorry."), back=[_("at least ur honest 😤")]),
                _r(_("Group chat!"), back=[_("sure jan 🙄")]),
                ],
            "ignore": {"cool": 1, "back": [_("cool cool cool 🙂")]},
            },
        ("simone", "klara"): {
            "say": _("\"%s\"\nDarling. Wrong window."),
            "replies": [
                _r(_("I know. Ignore it."), pts=1, back=[_("Already have. Don't make me do it twice.")], good=True),
                _r(_("My mother. She worries."), back=[_("Then call your mother. On someone else's time.")]),
                _r(_("Jealous?"), pts=-1, back=[_("Of whom? Don't flatter yourself. Or her.")]),
                ],
            "ignore": {"cool": 1, "back": [_("Noted.")]},
            },
        ("simone", "woman"): {
            "say": _("\"%s\"\nI'm assuming that was for someone with less taste."),
            "replies": [
                _r(_("It was. You're right."), pts=1, back=[_("I usually am.")], good=True),
                _r(_("Keeping my options open."), back=[_("Bold. Stupid, but bold. Once.")]),
                _r(_("It was for you!"), pts=-1, back=[_("It wasn't. Don't insult us both.")]),
                ],
            "ignore": {"cool": 1, "back": [_("Noted.")]},
            },
        }


init -1 python:
    LIVE_TEXTS = [

        ## Klara: small things, and a few facts she'll remember.
        _live("kl_battery", (18 * HR + 15, 19 * HR + 20),
            _txt("kl_battery", "klara", [_("how's your battery?? you know I panic if you go dark")], [
                _r(_("About half. I'm being careful."), fact=("battery", "ok"), back=[_("good boy 😌")], good=True),
                _r(_("Dying. If I go quiet, that's why."), fact=("battery", "low"), back=[_("CHARGE IT. there are sockets everywhere!!")]),
                _r(_("Full. I'm a responsible adult now."), fact=("battery", "full"), back=[_("who are you and what have you done with my boyfriend")]),
                ], ignore={"back": [_("hello?? 🙃")]})),

        _live("kl_voucher", (18 * HR + 40, 19 * HR + 35),
            _txt("kl_voucher", "klara", [_("did you use your food voucher?? what did you get 🍽")], [
                _r(_("Tuna sandwich. It was sad."), fact=("dinner", "tuna"), back=[_("sad tuna 😭 my poor baby")], good=True),
                _r(_("Ramen at the food court."), fact=("dinner", "ramen"), back=[_("ooh. airport ramen. very international")]),
                _r(_("Nothing. Saving myself for your bacalhau."), fact=("dinner", "nothing"), back=[_("EAT something!! the bacalhau will wait. it's a fish. it's patient")]),
                ], ignore={"back": [_("ok don't tell me 🙄")]})),

        _live("kl_company", (19 * HR + 10, 20 * HR + 40),
            _txt("kl_company", "klara", [_("are you talking to anyone or just sulking at the carpet? 😂")], [
                _r(_("Just me and the carpet."), fact=("company", "nobody"), back=[_("sulky carpet boy 🥺")], good=True),
                _r(_("An old couple who bet on everything."), fact=("company", "couple"), back=[_("lol cute. tell them to bet on us 💛")]),
                _r(_("A stag party. The leader is called Gaz."), fact=("company", "stag"), back=[_("oh no. stay away from the Gaz")]),
                ], ignore={"back": [_("sulking then. ok 😂")]})),

        _live("kl_cat", (19 * HR + 45, 21 * HR + 30),
            _txt("kl_cat", "klara", [_("Ines is trying to teach the cat to high five. it is going very badly 😂")], [
                _r(_("Tell him I'm proud of him anyway."), back=[_("he bit her. he says thank you")], good=True),
                _r(_("Tell Ines she's insane."), back=[_("she knows. she says hi")]),
                _r(_("❤️"), back=[_("💛")]),
                ])),

        _live("kl_song", (20 * HR + 30, 22 * HR),
            _txt("kl_song", "klara", [_("what song do we play at midnight?? I have the speaker ready")], [
                _r(_("The one from the first night. You know the one."), sus=-1, back=[_("...you remember?? ok I'm crying a bit")], good=True),
                _r(_("Something we can dance badly to."), back=[_("we dance badly to everything. perfect")]),
                _r(_("Whatever you want."), back=[_("boring 🙄 I'm picking ABBA")]),
                ])),

        _live("kl_check_dinner", (21 * HR, 22 * HR + 45),
            _txt("kl_check_dinner", "klara", [_("Marta's asking what you ate with the voucher. she says airport food is a human rights issue")], [
                _r(_("Tuna sandwich. The sad one."), check=("dinner", "tuna"), back=[_("she says that's a war crime 😂")]),
                _r(_("Ramen. It was fine."), check=("dinner", "ramen"), back=[_("she says 'fine' isn't a review")]),
                _r(_("Nothing yet. Bacalhau or death."), check=("dinner", "nothing"), back=[_("she says that's romantic and also stupid")]),
                ]), needs="dinner"),

        _live("kl_check_company", (21 * HR + 20, 22 * HR + 50),
            _txt("kl_check_company", "klara", [_("Ines wants to know who you've been hanging out with all night. I told her what you told me. remind me?")], [
                _r(_("Nobody. Me and the carpet."), check=("company", "nobody"), back=[_("loyal to the carpet 🫡")]),
                _r(_("The old couple. They're betting on us."), check=("company", "couple"), back=[_("Ines wants their number")]),
                _r(_("Gaz and the stag party."), check=("company", "stag"), back=[_("is Gaz ok")]),
                ]), needs="company"),

        _live("kl_check_laugh", (21 * HR + 10, 22 * HR + 50),
            _txt("kl_check_laugh", "klara", [_("ok random but what was the laugh on the phone earlier? it's been bugging me 😂")], [
                _r(_("A woman at the next table. Told you."), check=("laugh", "woman"), back=[_("mm. she sounded fun")]),
                _r(_("The TV. A comedy."), check=("laugh", "tv"), back=[_("a comedy in an airport. still weird")]),
                _r(_("What laugh?"), sus=1, back=[_("the LAUGH. on the call. a woman. laughing.")]),
                ]), needs="laugh"),

        _live("kl_miss", (22 * HR, 22 * HR + 55),
            _txt("kl_miss", "klara", [_("I miss you. that's it. that's the text")], [
                _r(_("Miss you more. Two hours."), back=[_("two hours 💛")], good=True),
                _r(_("I know."), back=[_("you're lucky you're cute")]),
                _r(_("Almost there."), back=[_("ALMOST")]),
                ])),

        ## Two at once: Klara and one of them. The easiest place in the game to send the wrong thing.
        _live("col_kiki", (19 * HR + 20, 22 * HR + 10),
            _txt("col_kiki_kl", "klara", [_("love you!! almost home 💛")], [
                _r(_("Love you more. See you at arrivals."), back=[_("💛💛💛")], good=True),
                _r(_("Two hours. Keep the champagne cold."), back=[_("he's freezing. he says hurry")]),
                ]),
            _txt("col_kiki_ki", "kiki", [_("where'd u go 🥺 chat misses u. I miss u. chat made me say that")], [
                _r(_("Tell chat I'll be back. Tell yourself too."), pts=3, back=[_("chat is SCREAMING. me too a bit")], good=True),
                _r(_("Busy. Save me a fry."), pts=1, back=[_("one fry. ONE.")]),
                ])),

        _live("col_morgan", (19 * HR, 22 * HR + 10),
            _txt("col_morgan_kl", "klara", [_("what are you doing right now? exactly right now")], [
                _r(_("Sitting at the gate. Missing you."), fact=("where", "gate"), back=[_("good. stay there and miss me")], good=True),
                _r(_("Nothing. Absolutely nothing."), back=[_("the most you thing you've ever said")]),
                ]),
            _txt("col_morgan_mo", "morgan", [_("The terrace is empty. Come and be quiet with me.")], [
                _r(_("On my way. I won't talk."), pts=3, back=[_("Good.")], good=True),
                _r(_("Can't right now. Later?"), pts=1, back=[_("Later is a place too. I'll be in it.")]),
                ])),

        _live("col_simone", (19 * HR + 30, 22 * HR + 10),
            _txt("col_simone_kl", "klara", [_("are you being good? 😇")], [
                _r(_("Always. Boringly good."), back=[_("boringly good is my favourite kind")], good=True),
                _r(_("Define good."), sus=1, back=[_("...I'm going to pretend you didn't say that")]),
                ]),
            _txt("col_simone_si", "simone", [_("Where are you. I'm bored and I'm wearing the good lipstick.")], [
                _r(_("Tell me where you are and I'll come and ruin it."), pts=3, back=[_("Better.")], good=True),
                _r(_("Behave. I'll find you."), pts=1, back=[_("I never behave. Find me faster.")]),
                ])),

        _live("col_two", (20 * HR, 22 * HR + 15),
            _txt("col_two_ki", "kiki", [_("is the girl in black ur friend?? she's SO scary. I love her")], [
                _r(_("Morgan? She's nicer than she looks. Don't tell her I said that."), pts=2, back=[_("I would NEVER. I'm telling her")], good=True),
                _r(_("Never seen her before in my life."), back=[_("ur a terrible liar it's cute")]),
                ]),
            _txt("col_two_mo", "morgan", [_("The pink one keeps waving at me. Is she yours? Explain.")], [
                _r(_("She's nobody's. She's just friendly."), pts=2, back=[_("Friendly. I've heard of it.")], good=True),
                _r(_("Wave back. It's New Year."), pts=1, back=[_("I waved. She screamed. Happy New Year.")]),
                ]),
            **{"if": lambda: not any(w in store.women_here_now for w in ("kiki", "morgan"))}),

        ## Morgan.
        _live("mo_view", (18 * HR + 30, 20 * HR + 30),
            _txt("mo_view", "morgan", [_("A man in the library is asleep under a book about leadership. Mouth open. Rate my view out of ten.")], [
                _r(_("Seven. The mouth is doing a lot of the work."), pts=3, back=[_("Generous. I'd have said six.")], good=True),
                _r(_("Sounds boring. Come and find me."), pts=1, back=[_("Everything sounds boring to people who don't look properly.")]),
                _r(_("😂😂😂"), back=[_("Use words. I'm old-fashioned.")]),
                ], ignore={"cool": 1})),

        _live("mo_burial", (19 * HR + 30, 21 * HR + 30),
            _txt("mo_burial", "morgan", [_("Quick. Burial or cremation. Don't think.")], [
                _r(_("Sky burial. Vultures. Efficient."), pts=3, back=[_("Correct. You'd be surprised how few people say vultures.")], good=True),
                _r(_("Cremation. Less admin."), pts=2, back=[_("Practical. I respect practical.")]),
                _r(_("Why are you asking me that??"), pts=1, back=[_("Professional curiosity. Relax.")]),
                ], ignore={"cool": 1})),

        _live("mo_sister", (20 * HR + 30, 22 * HR + 30),
            _txt("mo_sister", "morgan", [_("My sister texted 'can't wait to see you!!!!!!!!!!!' Eleven exclamation marks. I counted. What do I reply?")], [
                _r(_("'!' One. Let her work for the rest."), pts=3, back=[_("Sent. She's been typing for a minute. Best night of my life.")], good=True),
                _r(_("Don't reply. Let her wonder."), pts=2, back=[_("Cruel. I'm into it.")]),
                _r(_("'Me too!!!' Be nice. It's New Year."), pts=1, back=[_("Nice is for people with less complicated sisters.")]),
                ], ignore={"cool": 1})),

        _live("mo_after", (20 * HR, 22 * HR + 40),
            _txt("mo_after", "morgan", [_("I can still taste you. It's annoying. I'm trying to read.")], [
                _r(_("Read the same page again. I'll wait."), pts=3, back=[_("I've read it four times. It's about a funeral. I don't care.")], good=True),
                _r(_("Good."), pts=2, back=[_("Smug. Suits you, unfortunately.")]),
                _r(_("Sorry 😅"), pts=1, back=[_("Don't apologise for things you're not sorry for.")]),
                ], ignore={"cool": 1}),
            **{"if": lambda: store.stage["morgan"] == 2}),

        ## Kiki.
        _live("ki_fit", (18 * HR + 30, 20 * HR + 30),
            _txt("ki_fit", "kiki", [_("RATE MY FIT 1-10 🥺\n[photo: lilac buns, the pastel cardigan, a new pin shaped like a sad croissant]")], [
                _r(_("Eleven. The sad croissant is carrying."), pts=3, back=[_("ELEVEN!!! 😭 the croissant thanks you")], good=True),
                _r(_("Eight? I'm bad at fashion."), pts=2, back=[_("8 is valid. ur honesty is a 10 tho")]),
                _r(_("Cute 🙂"), pts=1, back=[_("cute?? JUST cute?? 😤 ok I'll take it")]),
                ], ignore={"cool": 1, "back": [_("🥲")]})),

        _live("ki_chat", (19 * HR + 30, 21 * HR + 30),
            _txt("ki_chat", "kiki", [_("chat is asking where my 'mysterious stranger' went 👀 what do I tell them")], [
                _r(_("Buying snacks for the streamer. Obviously."), pts=3, back=[_("they're SCREAMING. ur lore now")], good=True),
                _r(_("Nothing. Mystery is my brand."), pts=2, back=[_("ooh. ok mr brand 😏")]),
                _r(_("Tell them I'm nobody."), pts=1, back=[_("ur not nobody!!! 😤 chat says ur somebody")]),
                ], ignore={"cool": 1, "back": [_("chat says ur rude. I said ur busy 🙄")]})),

        _live("ki_bubbles", (20 * HR, 22 * HR),
            _txt("ki_bubbles", "kiki", [_("señor bubbles fell in the toilet. he's ok. he's in the hand dryer now. pray for him 🙏")], [
                _r(_("Holding a vigil. Tell him to be brave."), pts=3, back=[_("he says he's being SO brave 🥺")], good=True),
                _r(_("RIP Señor Bubbles 😭"), pts=2, back=[_("HE'S NOT DEAD 😭 he's just damp")]),
                _r(_("Why was he in the toilet?"), pts=1, back=[_("he WANTED TO SEE")]),
                ], ignore={"cool": 1}),
            **{"if": lambda: "kiki_bubbles" in store.flags}),

        _live("ki_tips", (19 * HR + 30, 22 * HR + 30),
            _txt("ki_tips", "kiki", [_("CHAT SENT U TIPS 💸 €35!!! they said 'for the croissant guy'. sent it to ur phone don't argue")], [
                _r(_("Spend it on something cute? It's yours really."), pts=2, back=[_("NO it's labelled 'croissant guy'. it's legally yours")]),
                _r(_("Tell chat I love them."), pts=3, back=[_("I told them. they're unwell now 😭")], good=True),
                _r(_("That's too much, really."), pts=1, back=[_("too late. it's in ur account. ur an influencer now")]),
                ], ignore={"cool": 1}, arrive={"money": 35, "why": _("Kiki's chat tipped you")}),
            **{"if": lambda: "on_stream" in store.flags}),

        _live("ki_after", (20 * HR, 22 * HR + 40),
            _txt("ki_after", "kiki", [_("ok I've been thinking about the kiss for 40 min straight and I've missed 3 donations 😳")], [
                _r(_("Only forty? I'm on an hour."), pts=3, back=[_("STOP 😳😳 chat is asking why I'm red")], good=True),
                _r(_("Worth it?"), pts=2, back=[_("SO worth it. chat can wait")]),
                _r(_("Focus! Content!"), pts=1, back=[_("wow ok mr manager 🙄")]),
                ], ignore={"cool": 1}),
            **{"if": lambda: store.stage["kiki"] == 2}),

        ## Simone.
        _live("si_martini", (18 * HR + 45, 20 * HR + 45),
            _txt("si_martini", "simone", [_("Deano got my martini wrong again. Defend him or don't.")], [
                _r(_("Don't. A man who can't make a martini can't be trusted."), pts=3, back=[_("Finally. Someone with standards.")], good=True),
                _r(_("Be nice. It's his twelfth hour."), pts=1, back=[_("Nice. How quaint.")]),
                _r(_("lol"), back=[_("Words, please. You're not twelve.")]),
                ], ignore={"cool": 1})),

        _live("si_paris", (20 * HR, 22 * HR),
            _txt("si_paris", "simone", [_("Settle something. Paris or Lisbon. One word.")], [
                _r(_("Lisbon."), pts=3, back=[_("Correct. Paris is a museum. Lisbon is a party.")], good=True),
                _r(_("Paris."), pts=2, back=[_("Wrong, but with conviction. I'll allow it.")]),
                _r(_("Depends on the company 😏"), pts=1, back=[_("Don't be cute. Answer the question.")]),
                ], ignore={"cool": 1})),

        _live("si_porter", (20 * HR, 22 * HR + 40),
            _txt("si_porter", "simone", [_("I've sent you fifty euros. For the carrying. Don't argue, it's a business expense.")], [
                _r(_("I'll spend it on you."), pts=3, back=[_("Obviously.")], good=True),
                _r(_("I'm not a porter."), pts=2, back=[_("Tonight you are. A very well paid one.")]),
                _r(_("Thank you!"), pts=1, back=[_("Don't thank me. It's vulgar.")]),
                ], ignore={"cool": 1}, arrive={"money": 50, "why": _("Simone paid you for the carrying")}),
            **{"if": lambda: store.stage["simone"] >= 2}),

        _live("si_after", (20 * HR, 22 * HR + 40),
            _txt("si_after", "simone", [_("That kiss was a solid eight. I'm told I'm a harsh marker.")], [
                _r(_("Eight? I'd like to resit."), pts=3, back=[_("Resits are at my discretion. I'm feeling discretionary.")], good=True),
                _r(_("What would make it a ten?"), pts=2, back=[_("Privacy.")]),
                _r(_("Only eight? 😢"), back=[_("Sulking takes it to a seven.")]),
                ], ignore={"cool": 1}),
            **{"if": lambda: store.stage["simone"] == 2}),
        ]
