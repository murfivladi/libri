# Power School 2 — Elettro-Schok

Книга по рукописи Влада «Libro 2 — Eletro Schok» (10 глав на 8 страницах). Я расширил её до 12 глав,
≈ 12 450 слов по-итальянски (книга 1 — 11 700). Главы 1–10 идут строго по сюжету Влада, его реплики сохранены
(с исправленной орфографией). Главы 11–12 придуманы: в рукописи не было примирения с Авророй и крючка на книгу 3.

Тексты: `libro-02/capitoli/` (IT) и `libro-02/capitoli-ru/` (RU). Места картинок уже стоят в тексте
(`[[tavola:cap04a|…]]`): положишь `immagini/cap04a.jpg` — и после `python3 build.py` картинка появится.
**Картинки, как и в книге 1, генерирует Влад** (ни одной не генерировал, деньги не тратил).

Размер: тавлы 768×1024, обложка 832×1248 (2:3). Референсы — в `libro-02/riferimenti/`.
Стиль (в конце каждого промпта) — тот же, что в книге 1:

```
vibrant children's book illustration, dynamic cartoon style with a light anime influence, bright Mediterranean light, glowing water and electric effects, expressive faces, clean shapes, rich detail, no text, no letters, no watermark
```

Старые референсы из книги 1 (aurora, simone, vox, prof, compagni, robot) используются снова.

---

## 1. Новые персонажи (карточки и промпты для референсов)

### ox — O.X., живая броня
- Лицо из жёлтых пикселей (два глаза, рот), появляется на экране на груди, на визоре шлема или в телевизоре дома.
- Ворчливый, хриплый голос «как старое радио», боится воды, ревнует к Кьяре. Делает сердечки, когда смущается.

```
character reference sheet, plain white background, expression sheet of a simple yellow pixel-art face on black screens: angry face with crooked eyebrows and a zigzag mouth, happy big smile, scared round eyes, two pixel hearts, sleepy small eyes, shown on a square chest screen of a dark graphite armor, on a round helmet visor and on a living-room TV, vibrant children's book illustration, dynamic cartoon style with a light anime influence, no text, no letters, no watermark
```

### marco_stefano — Марко и Стефано, ребята огня
- Двоюродные братья, 13 лет. Марко: высокий рыжий **чуб** (никому не трогать). Стефано: стрижка налысо. *Придумано:* Марко в красной футболке, Стефано в оранжевой толстовке, оба в джинсах.

```
character reference sheet, full body front view plus close-ups of the faces, plain white background, two 13-year-old Sicilian boy cousins with fire powers: Marco with a tall proud red quiff hairstyle, red t-shirt, small flames on his palms; Stefano with a buzz cut, orange hoodie, smoke coming from his hands, cheeky grins, jeans and sneakers, vibrant children's book illustration, dynamic cartoon style with a light anime influence, no text, no letters, no watermark
```

### mia — Миа, сила музыки
- Спокойная, из Сиракуз. **Синяя юбка с нотами** (из текста). Достаёт из воздуха светящиеся ноты.
- *Придумано:* чёрные кудрявые волосы до плеч, белая блузка, золотистые ноты вокруг рук.

```
character reference sheet, full body front view, side view plus a close-up of the face, plain white background, Mia, a calm 12-year-old Sicilian girl, shoulder-length black curly hair, gentle serene smile, white blouse, dark blue skirt embroidered with musical notes, small glowing golden musical notes floating from her fingers, vibrant children's book illustration, dynamic cartoon style with a light anime influence, no text, no letters, no watermark
```

### chiara — Кьяра, электроподруга
- Из текста: жёлто-оранжевый свитер, короткие каштановые волосы, брюки, полные статического электричества.
- *Придумано:* свитер в широкую полоску, великоват; волосы-«одуванчик» торчат во все стороны; вельветовые коричневые брюки, которые искрят; глаза светятся, как лампочки.

```
character reference sheet, full body front view, side view and back view plus a close-up of the face, plain white background, Chiara, an energetic 13-year-old Sicilian girl, short brown bob hair standing up all around her head from static electricity like a dandelion, oversized yellow and orange wide-striped sweater with rolled-up sleeves, brown corduroy trousers with tiny blue sparks, bright glowing eyes, mischievous grin, vibrant children's book illustration, dynamic cartoon style with a light anime influence, glowing electric effects, no text, no letters, no watermark
```

### uap — U.A.P.
- Из текста: жёлто-красное НЛО с кучей антенн. *Придумано:* размером с тарелку, полосатое, антенны с цветными шариками, три лампочки снизу.

```
reference sheet of a small toy-like flying saucer the size of a dinner plate, yellow and red stripes, round and domed like a squashed spinning top, about ten crooked antennas of different lengths with colorful balls on the tips, three blinking lights underneath, homemade look with visible screws, plain white background, vibrant children's book illustration, dynamic cartoon style, no text, no letters, no watermark
```

### sfere — чёрные шары
- Из текста: маленькие чёрные шары с красными глазами; при попадании плюются водой; собираются в одного гигантского робота.

```
reference sheet, plain white background, a small glossy black sphere robot the size of a football with two glowing red dot eyes and a small black gear-and-eye symbol painted on it, shown alone, in a group bouncing, and many of them assembled into one giant humanoid robot with huge arms and a round head with two big red eyes, vibrant children's book illustration, dynamic cartoon style with a light anime influence, no text, no letters, no watermark
```

### vox_risoluta — истинная форма Симоне
- Из текста: броня целиком электрическая, телевизор с лицом O.X. — в голове.
- *Придумано:* броня из жёлто-голубого света, сквозь неё виден прозрачный мальчик, щупальца — 4 молнии, вместо шлема — круглый светящийся экран с лицом O.X.

```
character reference sheet, full body front view and side view, plain white background, a 13-year-old boy in an armor made entirely of crackling yellow and blue electricity shaped like his graphite armor, the boy faintly visible inside, his yellow hair streak turned into a tiny lightning bolt, four lightning bolts instead of metal tentacles, instead of a helmet a round glowing screen showing a calm yellow pixel face, vibrant children's book illustration, dynamic cartoon style with a light anime influence, glowing electric effects, no text, no letters, no watermark
```

---

## 2. Промпты иллюстраций (обложка + 23 тавлы, 2–3 на главу)

### copertina (832×1248) — Реф: vox_risoluta, aurora
```
vertical book cover composition with empty space at the top for the title and at the bottom, Simone in his electric resolute form as in the reference standing in the center of a school theater hall, a dark storm cloud above him shooting many lightning bolts down onto him, Aurora as in the reference behind red bars of a cage cheering for him, broken black spheres with red eyes scattered on the floor, vibrant children's book illustration, dynamic cartoon style with a light anime influence, bright glowing electric effects, expressive faces, clean shapes, rich detail, no text, no letters, no watermark
```

### Глава 1 — Il segreto va a galla
**cap01a** — Реф: vox, compagni
```
Simone as in the reference wearing his graphite armor without the helmet, proudly parading into a sunny classroom like a king, a crown of small yellow and blue electric sparks spinning around his head, classmates laughing at their desks, sea view through big windows, vibrant children's book illustration, dynamic cartoon style with a light anime influence, glowing electric effects, rich detail, no text, no letters, no watermark
```
**cap01b** — Реф: vox, ox, mia, marco_stefano
```
close-up of the square screen on the chest of a graphite armor showing an angry yellow pixel face with crooked eyebrows and a zigzag mouth, Simone as in the reference behind it covering his face with his hands, surprised classmates as in the references with open mouths, vibrant children's book illustration, dynamic cartoon style with a light anime influence, expressive faces, no text, no letters, no watermark
```

### Глава 2 — Il partner inaspettato
**cap02a** — Реф: simone, aurora, prof, ox
```
classroom scene, Simone as in the reference pointing at Aurora as in the reference and choosing her as partner, Aurora looking up with a small surprised smile, the yellow pixel face on his chest screen grumpy and looking at another girl, the teacher as in the reference holding a silver whistle and a coffee cup, vibrant children's book illustration, dynamic cartoon style with a light anime influence, expressive faces, rich detail, no text, no letters, no watermark
```

### Глава 3 — Uniamo le forze
**cap03a** — Реф: vox, aurora
```
a rocky battle arena shaped like a small Greek theater, V.O.X. as in the reference digging a hole with his four drill-like metal tentacles, water gushing from a broken pipe, Aurora as in the reference filling the hole with swirling water, fireballs flying around, vibrant children's book illustration, dynamic cartoon style with a light anime influence, glowing water and electric effects, rich detail, no text, no letters, no watermark
```
**cap03b** — Реф: marco_stefano
```
Marco as in the reference with his tall red quiff soaked and flopped over his forehead, furious face, shooting needle-thin white-blue flames from his hands, Stefano behind him looking worried, rocky arena, vibrant children's book illustration, dynamic cartoon style with a light anime influence, glowing fire effects, expressive faces, no text, no letters, no watermark
```

### Глава 4 — Il litigio
**cap04a** — Реф: vox, aurora
```
V.O.X. as in the reference spreading his tentacles around Aurora as in the reference to protect her, but two tentacles go the wrong way and one accidentally knocks her down next to a pool of water, a small flame flying towards her arm, dramatic moment, vibrant children's book illustration, dynamic cartoon style with a light anime influence, rich detail, no text, no letters, no watermark
```
**cap04b** — Реф: simone, aurora
```
a school corridor by a window overlooking Isola Bella, Aurora as in the reference with a white bandage on her arm, cold angry face, Simone as in the reference in his armor without helmet, upset and angry, the two arguing, sad afternoon light, vibrant children's book illustration, dynamic cartoon style with a light anime influence, expressive faces, no text, no letters, no watermark
```

### Глава 5 — La festa
**cap05a** — Реф: ox, marco_stefano, mia, simone
```
a cosy Sicilian living room full of cables, a big TV on the wall showing a huge happy yellow pixel face, Marco as in the reference jumping back into a coat rack in surprise, Mia and Stefano as in the references staring, Simone as in the reference putting his armor on a stand like a shop mannequin, vibrant children's book illustration, dynamic cartoon style with a light anime influence, rich detail, no text, no letters, no watermark
```
**cap05b** — Реф: simone, mia, ox
```
Simone as in the reference crying on a sofa with his face in his hands, Mia as in the reference sitting next to him placing a small glowing blue musical note on his shoulder like a butterfly, a sad yellow pixel face on the TV, colorful musical notes hanging from the ceiling like party garlands, vibrant children's book illustration, dynamic cartoon style with a light anime influence, expressive faces, no text, no letters, no watermark
```

### Глава 6 — U.A.P.
**cap06a** — Реф: vox
```
a small attic bedroom with a round window showing the sea and Mount Etna, posters of thunderstorms on the walls, a hand-drawn map of Taormina, a desk full of screwdrivers and circuit boards with an old homemade computer, Simone in his armor as in the reference typing, evening light, vibrant children's book illustration, dynamic cartoon style with a light anime influence, rich detail, no text, no letters, no watermark
```
**cap06b** — Реф: vox, uap
```
the small yellow and red flying saucer as in the reference bursting out of a dusty cardboard box in an attic bedroom, antennas spinning, Simone as in the reference smiling, the pixel face on his chest screen suspicious, vibrant children's book illustration, dynamic cartoon style with a light anime influence, glowing electric effects, no text, no letters, no watermark
```

### Глава 7 — Da quanto tempo
**cap07a** — Реф: chiara, uap, vox
```
Piazza IX Aprile in Taormina at sunset, checkered black and white pavement, church steps and clock tower, Chiara as in the reference standing on the church steps with the small flying saucer on her shoulder, V.O.X. as in the reference taking off his helmet in surprise, tourists with ice cream, vibrant children's book illustration, dynamic cartoon style with a light anime influence, bright Mediterranean light, rich detail, no text, no letters, no watermark
```
**cap07b** — Реф: chiara, simone
```
Simone as in the reference and Chiara as in the reference sitting on a stone wall above the bay of Taormina at dusk, purple sea, Mount Etna with a red glowing dot on the summit, Chiara with an arm around his shoulders, a tiny spark between them, emotional quiet moment, vibrant children's book illustration, dynamic cartoon style with a light anime influence, no text, no letters, no watermark
```

### Глава 8 — Lo scontro
**cap08a** — Реф: chiara, vox, uap
```
a small town football field on a hill at night, worn grass, goals without nets, yellow street lamps with moths, Chiara and V.O.X. as in the references facing each other in the center circle, the small flying saucer sitting on the crossbar like a referee, vibrant children's book illustration, dynamic cartoon style with a light anime influence, glowing electric effects, no text, no letters, no watermark
```
**cap08b** — Реф: chiara, vox
```
V.O.X. as in the reference appearing behind Chiara as in the reference in a blue teleport flash, many fading electric afterimages of him all around the football field, Chiara turning in surprise, night, vibrant children's book illustration, dynamic cartoon style with a light anime influence, glowing electric effects, no text, no letters, no watermark
```
**cap08c** — Реф: chiara, vox
```
Chiara as in the reference with her arms raised like a conductor, dark swirling storm clouds above a football field, dozens of huge white and purple lightning bolts striking the grass all around V.O.X. as in the reference, burned circles on the grass, epic, vibrant children's book illustration, dynamic cartoon style with a light anime influence, glowing electric effects, no text, no letters, no watermark
```

### Глава 9 — Invasione alla scuola
**cap09a** — Реф: sfere, compagni, aurora, prof
```
a school theater hall with red curtains and a balcony with iron railings, the floor covered with hundreds of black sphere robots with red eyes as in the reference, a big round cage of red metal bars in the middle with the classmates, Aurora with a bandage and the teacher as in the references inside, seen from the balcony, vibrant children's book illustration, dynamic cartoon style with a light anime influence, rich detail, no text, no letters, no watermark
```
**cap09b** — Реф: vox, sfere
```
V.O.X. as in the reference fighting hundreds of bouncing black sphere robots with lightning and spinning tentacles, exploding spheres spitting jets of water onto his armor, steam and sparks, vibrant children's book illustration, dynamic cartoon style with a light anime influence, glowing water and electric effects, no text, no letters, no watermark
```
**cap09c** — Реф: sfere, vox
```
the last black spheres clicking together on a theater stage into one giant robot as tall as the balcony with huge arms and a round head with two big red eyes, V.O.X. as in the reference soaked and weak below raising his arm with only a wisp of smoke, vibrant children's book illustration, dynamic cartoon style with a light anime influence, dramatic, no text, no letters, no watermark
```

### Глава 10 — Elettro-Schok
**cap10a** — Реф: aurora, mia, marco_stefano, compagni
```
the classmates inside a cage of red bars shouting with all their hearts, Aurora as in the reference in front pressing her face to the bars, Mia, Marco and Stefano as in the references next to her, V.O.X. lying on the wet floor in the background, emotional, vibrant children's book illustration, dynamic cartoon style with a light anime influence, expressive faces, no text, no letters, no watermark
```
**cap10b** — Реф: vox, prof
```
inside a school theater a grey storm cloud forms under the balcony and twenty huge white-blue lightning bolts strike the boy in armor lying on the floor, classmates in a cage watching in awe, the teacher as in the reference putting her red glasses back on, vibrant children's book illustration, dynamic cartoon style with a light anime influence, glowing electric effects, no text, no letters, no watermark
```
**cap10c** — Реф: vox_risoluta, sfere
```
Simone in his electric resolute form as in the reference firing one gigantic lightning bolt as thick as a tree trunk upwards into the head of the giant black robot, the water on the floor turning into steam, blinding white light, vibrant children's book illustration, dynamic cartoon style with a light anime influence, glowing electric effects, epic, no text, no letters, no watermark
```

### Глава 11 — La pace
**cap11a** — Реф: aurora, vox, ox
```
Aurora as in the reference kneeling and gently taking the helmet off Simone as in the reference, who sits exhausted on the theater floor among black robot pieces in his dented armor, a sleepy yellow pixel face on his chest screen, tears and a smile, vibrant children's book illustration, dynamic cartoon style with a light anime influence, expressive faces, no text, no letters, no watermark
```
**cap11b** — Реф: compagni, mia, marco_stefano, simone, aurora, prof
```
the whole class laughing together in a circle in the school theater, Simone as in the reference holding his belly laughing, Marco touching his quiff worried, Mia raising her hands, Aurora blushing and laughing, the teacher smiling with one corner of her mouth, an owl laughing, vibrant children's book illustration, dynamic cartoon style with a light anime influence, expressive faces, no text, no letters, no watermark
```

### Глава 12 — L'occhio che guarda
**cap12a** — Реф: aurora, chiara, uap
```
a sunny school courtyard with lemon trees, Aurora as in the reference and Chiara as in the reference meeting and smiling at each other, the small flying saucer hovering between them, classmates watching, vibrant children's book illustration, dynamic cartoon style with a light anime influence, bright Mediterranean light, no text, no letters, no watermark
```
**cap12b** — Реф: simone, aurora, chiara, mia, marco_stefano, ox
```
a joyful birthday party at night in a cosy Sicilian living room, Simone as in the reference blowing out thirteen candles on a lopsided lightning-shaped lemon cake held by Aurora as in the reference, Chiara, Mia, Marco and Stefano as in the references cheering, a yellow pixel face with a party hat on the TV, an old grandfather in an armchair, musical notes on the ceiling, vibrant children's book illustration, dynamic cartoon style with a light anime influence, warm light, no text, no letters, no watermark
```

---

## 3. Что придумано (утверди или поправь)

1. **Название**: оставил твоё «Elettro-Schok» (по-русски «Электро-Шок»). В рукописи «Eletro Schok»; правильно по-итальянски «Elettro-Shock». Скажи, какой вариант нужен.
2. Ребят огня в книге 1 был один, без имени. Теперь их двое — **Марко и Стефано**, двоюродные братья; рассказчица объясняет, что раньше называла их одним словом. **Миа** — новенькая с января, из Сиракуз.
3. Время: майский четверг, Симоне исполняется 13. Поединки теперь по четвергам (в книге 1 — по вторникам).
4. **O.X.** проснулся в «электрическую ночь» из книги 1, когда электричество Симоне попало в броню у печки. Первое слово он сказал на озере (сердечки). V.O.X. = «V» (Симоне) + «O.X.» (броня).
5. В поединке щупальца пошли в две стороны, потому что Симоне и O.X. хотели разного (Симоне защищал Аврору, O.X. — схемы от воды). На этом держится вся книга.
6. **U.A.P.** = *Unità Aerea Postale*: почтовое НЛО, которое Симоне и Кьяра собрали в 5-м классе. Кьяра однажды «ударила» броню тысячей вольт, поэтому O.X. её не любит.
7. **Площадь Хиро** = площадь IX Апреля (детское название, от «heroes»). Кьяра живёт в Кастельмоле.
8. Родители Симоне в Мессине у тёти; дома только дедушка Тури.
9. **Глава 11 (примирение)**: Симоне понимает ошибку («нас было двое, и никто не думал о ней»), O.X. просит прощения; «С М…» — это был Марко, а не Миа (Аврора ревновала). Аврора даёт Симоне прозвище «Электро-Шок».
10. **Глава 12**: в каждом шаре была камера. Кто-то нарочно доводит учеников до истинной формы, чтобы её записать. Надпись: «DUE. MANCANO GLI ALTRI.» — крючок на книгу 3.
11. В истинной форме Симоне сначала высушивает пол, чтобы молния не ударила одноклассников через воду (урок из книги 1).
