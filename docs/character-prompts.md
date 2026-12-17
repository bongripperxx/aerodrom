# Layover — prompti za likove

Isti pristup kao za Ten Days in L.A.: **čisti VN sprite** (anime/semi-realistic), od glave do koljena, neutralna poza, **prozirna ili čisto bijela pozadina** da se lako izreže za Ren'Py. Prompti su na engleskom jer ih generatori najbolje razumiju.

Gotove slike idu u `game/images/char/` kao `<lik>_<odjeća>_<izraz>.webp` (npr. `morgan_coat_smirk.webp`) i igra ih sama pokupi, kao u Passport Virginu.

## Zajednički stilski blok (dodaj na kraj svakog prompta)
```
visual novel character sprite, standing pose from head to knees, facing viewer, slight three-quarter angle, clean lineart, soft cel shading, cold night-time airport lighting with warm gold accents, consistent character design, plain white background, high detail face, adult woman, mature facial features
```

## Zajednički negative prompt (SD/SDXL)
```
child, teen, young-looking, loli, petite childlike body, school uniform, chibi, nude, extra fingers, extra limbs, bad hands, deformed, blurry, lowres, watermark, text, signature, cropped head, multiple characters, background clutter
```

## Pravila
- Sve su odrasle i to mora biti očito na slici: **Kiki 25, Morgan 27, Klara 28, Simone 29, Ema 41**. Ne briši "adult woman", dob ni "mature facial features" iz prompta.
- Kod Kiki je to najvažnije: kawaii je **stil odijevanja**, ne tijelo ni lice. Odrasle proporcije, odraslo lice, šminka kakvu nosi odrasla žena.
- Kad dobiješ lice koje ti se sviđa: zapamti **seed** ili koristi **character reference** i za sve izraze i odjeće koristi istu sliku.
- Izraze radi img2img / inpaint samo na licu (denoise 0.35–0.5) da tijelo i odjeća ostanu isti.

---

## Morgan Vale (27) — gotičarka
Šminkerica u pogrebnom poduzeću, suh humor, potajno čita ljubiće o vampirima.

**Base prompt**
```
Morgan Vale, 27-year-old woman, adult, slim tall build, pale porcelain skin, long straight jet-black hair with blunt bangs, grey eyes with heavy black eyeliner, black lipstick, a faint freckle under one eye, silver rings on most fingers, deadpan half-lidded expression, wearing a long black wool coat over a black lace-trimmed dress, black tights, chunky platform boots, holding a book with a plain dust jacket
```
**Tag verzija**
```
1girl, solo, adult woman, 27 years old, goth, pale skin, long black hair, blunt bangs, grey eyes, heavy eyeliner, black lipstick, silver rings, long black coat, black dress, black tights, platform boots, holding book, deadpan
```
**Odjeće:** `coat` (kaput, knjižnica) · `terrace` (kaput raskopčan, šal, cigareta s klinčićima, snijeg u kosi) · `c30` (bez kaputa, crna haljina, crveni šal)
**Izrazi:** `neutral deadpan` · `smirk` · `caught out, embarrassed` · `soft smile` · `annoyed` · `laughing quietly`

---

## Kiki Moreira (25) — kawaii
Streamerica (kikiboom, 410k), glasna, topla, oštrija nego što izgleda; ima hipoteku i računovođu.

**Base prompt**
```
Kiki Moreira, 25-year-old woman, adult with mature face and adult proportions, Brazilian-Japanese, warm light-tan skin, lilac pastel hair in two buns with loose strands, big expressive brown eyes, glossy pink lips, light pink blush, pink glitter on her cheekbones, heart-shaped sunglasses pushed up on her head, wearing an oversized pastel pink cardigan over a white crop top, high-waisted lilac skirt, white platform trainers, phone with many charms in her hand, bright cheeky grin
```
**Tag verzija**
```
1girl, solo, adult woman, 25 years old, mature face, lilac hair, double bun, brown eyes, pink lips, glitter on cheeks, heart sunglasses on head, pastel cardigan, crop top, lilac skirt, platform sneakers, phone charms, grin
```
**Odjeće:** `claw` (kardigan, s plišanim aksolotlom) · `stream` (isto, ring light) · `pod` (bez kardigana, kosa napola raspuštena, u čarapama)
**Izrazi:** `grin` · `pout` · `screaming excited` · `shy blush` · `hurt` · `soft smile`

---

## Simone Laurent (29) — light skin
Brand direktorica za kuću šampanjca, otac s Martiniquea, majka Parižanka. Hladnokrvna, sve pregovara, uvijek ona vodi.

**Base prompt**
```
Simone Laurent, 29-year-old woman, adult, mixed race, light brown skin, honey-brown curly hair worn loose, freckles across the nose and cheeks, hazel eyes, full lips with nude lipstick, gold hoop earrings, elegant confident posture, one eyebrow slightly raised, wearing a tailored camel coat over a black silk blouse and high-waisted black trousers, black heels, a leather laptop bag on her shoulder
```
**Tag verzija**
```
1girl, solo, adult woman, 29 years old, light brown skin, mixed race, curly hair, honey brown hair, freckles, hazel eyes, gold hoop earrings, camel coat, black silk blouse, black trousers, high heels, confident, raised eyebrow
```
**Odjeće:** `coat` (kaput, bar) · `dutyfree` (kaput skinut, svileni šal) · `lounge` (bez cipela, čaša šampanjca) · `towel` (bijeli ručnik, mokre kovrče)
**Izrazi:** `cool neutral` · `amused smirk` · `raised eyebrow` · `commanding` · `genuine laugh` · `bored`

---

## Ema Novak (41) — milf, prva koju upoznaš
Interijerska arhitektica, razvedena, ide u Lisabon ostaviti tipa. Rani "bait": soba 12 u tranzitnom hotelu.

**Base prompt**
```
Ema Novak, 41-year-old woman, mature adult, curvy elegant figure, auburn wavy shoulder-length hair, green-brown eyes, subtle laugh lines, red lipstick, reading glasses on a thin gold chain around her neck, confident knowing half-smile, wearing an open cream trench coat over a fitted dark green wrap dress, nude heels, holding two plastic cups of red wine
```
**Tag verzija**
```
1girl, solo, mature woman, 41 years old, milf, auburn hair, wavy hair, red lipstick, glasses chain, laugh lines, cream trench coat, green dress, high heels, holding cup, confident smile
```
**Odjeće:** `trench` (gate, s vinom) · `room` (soba 12, bez kaputa, zelena haljina) · `robe` (bijeli hotelski ogrtač, mokra kosa)
**Izrazi:** `knowing smile` · `amused laugh` · `seductive` · `raised eyebrow` · `bored` · `soft`

---

## Klara Marić (28) — djevojka
Arhitektica u Lisabonu. Pojavljuje se na lock screenu, na telefonu, na dolascima i u tajnom završetku.

**Base prompt**
```
Klara Maric, 28-year-old woman, adult, dark brown wavy shoulder-length hair, warm brown eyes, olive skin, natural make-up, bright open smile, wearing a yellow coat over a cream knit sweater, holding a handwritten cardboard sign that says LIAR with a heart
```
**Odjeće:** `lockscreen` (žuta haljina sa suncokretima, smije se) · `arrivals` (žuti kaput, karton) · `home` (žuti kaput otvoren, crna čipka ispod, za tajni završetak)
**Izrazi:** `laughing` · `happy` · `suspicious` · `hurt, quiet` · `soft, in love`

---

## Protagonist
Nema sprite (igra je iz prvog lica), ali za CG-ove: **muškarac, 29, kratka tamna kosa, trodnevna brada, tamnoplava jakna, bijela košulja**. Lice uglavnom izvan kadra ili u sjeni.
