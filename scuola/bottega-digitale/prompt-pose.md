# «Bottega Digitale» · prompt per personaggi e pose (capitolo 1)

Vlad genera le immagini da solo e le manda in chat. Impostazioni consigliate: **Nano Banana 2.1** (google/gemini-nano-banana-2.1), risoluzione **1K**, formato **2:3** (verticale; scene **3:2**), con **un'immagine di riferimento**: la scheda del personaggio in `riferimenti/<nome>.jpg`.
Nome del file da mandare: `<nome>-<posa>` (es. `rocco-pensa`). Sfondo bianco: lo togliamo noi (`scontorna.py`).
Già pronte (le ha fatte l'AI): schede di Nina, Rocco, Amira, Leo, Zia Pina, Bug. Da fare prima: le **schede di Turi e Granitino** (senza riferimento), poi le pose.

## 1. `turi.jpg (scheda)`
Riferimento: nessuno (è la scheda nuova)

```
Signor Turi, a round jolly Sicilian granita seller aged about 55, bald head with a thick grey moustache, rosy cheeks; white short-sleeved shirt, red-and-white striped apron, white paper hat. Character reference sheet: full body of the character standing, front view, neutral friendly pose, plain light neutral background, clear details of face, hair and clothes. No text, no letters, no watermark. Style: modern flat vector cartoon illustration for a contemporary Italian middle-school computer science textbook: simple rounded geometric shapes, big round expressive eyes, small pink cheek dots, flat bright colors with very soft subtle shading, thin dark navy outlines, clean white background, friendly, playful and modern, no text, no letters, no numbers, no watermark.
```

## 2. `granitino.jpg (scheda)`
Riferimento: nessuno (è la scheda nuova)

```
Granitino, a small retro kiosk robot shaped like a white and lemon-yellow box on two little wheels, a round glass dome head with two simple black dot eyes and a small smile shown on a screen, two bendy arms with spoon-shaped hands, a little lemon on top of the dome. Character reference sheet: full body of the character, front view, neutral friendly pose, plain light neutral background, clear details. No text, no letters, no watermark. Style: modern flat vector cartoon illustration for a contemporary Italian middle-school computer science textbook: simple rounded geometric shapes, big round expressive eyes, small pink cheek dots, flat bright colors with very soft subtle shading, thin dark navy outlines, clean white background, friendly, playful and modern, no text, no letters, no numbers, no watermark.
```

## 3. `zia_pina-spiega`
Riferimento: `riferimenti/zia_pina.jpg`

```
Keep exactly the same character as in the reference image (same face, hair, clothes and colors). Zia Pina, a lively Sicilian woman aged about 68, short silver-grey hair styled in a neat bob, round red glasses, warm smile; colorful ceramic-patterned blouse with blue and yellow Sicilian majolica motifs, long dark teal skirt, a vintage floppy disk hanging as a pendant on her necklace. Pose: explaining something important, one hand raised with the index finger up, the other hand open, warm confident smile. Single character, full body, centered, plain pure white background, no other characters, no shadow on the ground, no text, no letters, no watermark. Style: modern flat vector cartoon illustration for a contemporary Italian middle-school computer science textbook: simple rounded geometric shapes, big round expressive eyes, small pink cheek dots, flat bright colors with very soft subtle shading, thin dark navy outlines, clean white background, friendly, playful and modern, no text, no letters, no numbers, no watermark.
```

## 4. `zia_pina-caffe`
Riferimento: `riferimenti/zia_pina.jpg`

```
Keep exactly the same character as in the reference image (same face, hair, clothes and colors). Zia Pina, a lively Sicilian woman aged about 68, short silver-grey hair styled in a neat bob, round red glasses, warm smile; colorful ceramic-patterned blouse with blue and yellow Sicilian majolica motifs, long dark teal skirt, a vintage floppy disk hanging as a pendant on her necklace. Pose: holding a small espresso cup, amused proud look, slightly leaning. Single character, full body, centered, plain pure white background, no other characters, no shadow on the ground, no text, no letters, no watermark. Style: modern flat vector cartoon illustration for a contemporary Italian middle-school computer science textbook: simple rounded geometric shapes, big round expressive eyes, small pink cheek dots, flat bright colors with very soft subtle shading, thin dark navy outlines, clean white background, friendly, playful and modern, no text, no letters, no numbers, no watermark.
```

## 5. `rocco-pensa`
Riferimento: `riferimenti/rocco.jpg`

```
Keep exactly the same character as in the reference image (same face, hair, clothes and colors). Rocco, a 13-year-old tall thin thoughtful boy with neat short wavy red-brown hair, many freckles, light skin, square black glasses; navy blue sweater with a small white chess knight on the chest over a white collared shirt, grey chinos, brown shoes. Pose: thinking hard, one hand on his chin, eyes looking up, a chess pawn in the other hand. Single character, full body, centered, plain pure white background, no other characters, no shadow on the ground, no text, no letters, no watermark. Style: modern flat vector cartoon illustration for a contemporary Italian middle-school computer science textbook: simple rounded geometric shapes, big round expressive eyes, small pink cheek dots, flat bright colors with very soft subtle shading, thin dark navy outlines, clean white background, friendly, playful and modern, no text, no letters, no numbers, no watermark.
```

## 6. `rocco-indica`
Riferimento: `riferimenti/rocco.jpg`

```
Keep exactly the same character as in the reference image (same face, hair, clothes and colors). Rocco, a 13-year-old tall thin thoughtful boy with neat short wavy red-brown hair, many freckles, light skin, square black glasses; navy blue sweater with a small white chess knight on the chest over a white collared shirt, grey chinos, brown shoes. Pose: pointing to the side with an open hand as if showing a diagram, explaining calmly. Single character, full body, centered, plain pure white background, no other characters, no shadow on the ground, no text, no letters, no watermark. Style: modern flat vector cartoon illustration for a contemporary Italian middle-school computer science textbook: simple rounded geometric shapes, big round expressive eyes, small pink cheek dots, flat bright colors with very soft subtle shading, thin dark navy outlines, clean white background, friendly, playful and modern, no text, no letters, no numbers, no watermark.
```

## 7. `amira-laptop`
Riferimento: `riferimenti/amira.jpg`

```
Keep exactly the same character as in the reference image (same face, hair, clothes and colors). Amira, a 12-year-old energetic girl with warm brown skin, dark curly hair in two puffy buns, dark eyes, big confident grin; purple hoodie with the sleeves pushed up, black joggers, white high-top sneakers, small headphones around her neck. Pose: sitting cross-legged and typing very fast on an open grey laptop on her knees, excited grin. Single character, full body, centered, plain pure white background, no other characters, no shadow on the ground, no text, no letters, no watermark. Style: modern flat vector cartoon illustration for a contemporary Italian middle-school computer science textbook: simple rounded geometric shapes, big round expressive eyes, small pink cheek dots, flat bright colors with very soft subtle shading, thin dark navy outlines, clean white background, friendly, playful and modern, no text, no letters, no numbers, no watermark.
```

## 8. `amira-esulta`
Riferimento: `riferimenti/amira.jpg`

```
Keep exactly the same character as in the reference image (same face, hair, clothes and colors). Amira, a 12-year-old energetic girl with warm brown skin, dark curly hair in two puffy buns, dark eyes, big confident grin; purple hoodie with the sleeves pushed up, black joggers, white high-top sneakers, small headphones around her neck. Pose: jumping with joy, both fists up, eyes closed, big happy grin. Single character, full body, centered, plain pure white background, no other characters, no shadow on the ground, no text, no letters, no watermark. Style: modern flat vector cartoon illustration for a contemporary Italian middle-school computer science textbook: simple rounded geometric shapes, big round expressive eyes, small pink cheek dots, flat bright colors with very soft subtle shading, thin dark navy outlines, clean white background, friendly, playful and modern, no text, no letters, no numbers, no watermark.
```

## 9. `nina-disegna`
Riferimento: `riferimenti/nina.jpg`

```
Keep exactly the same character as in the reference image (same face, hair, clothes and colors). Nina, a 12-year-old creative girl with a short black bob haircut with straight bangs and a small yellow hair clip, dark brown eyes, light olive skin; mint green oversized t-shirt with a small paint-splash print, denim overall shorts over black tights, colorful sneakers, a stylus pen tucked behind her ear. Pose: drawing on a big tablet with her stylus pen, focused and happy, tongue slightly out. Single character, full body, centered, plain pure white background, no other characters, no shadow on the ground, no text, no letters, no watermark. Style: modern flat vector cartoon illustration for a contemporary Italian middle-school computer science textbook: simple rounded geometric shapes, big round expressive eyes, small pink cheek dots, flat bright colors with very soft subtle shading, thin dark navy outlines, clean white background, friendly, playful and modern, no text, no letters, no numbers, no watermark.
```

## 10. `nina-idea`
Riferimento: `riferimenti/nina.jpg`

```
Keep exactly the same character as in the reference image (same face, hair, clothes and colors). Nina, a 12-year-old creative girl with a short black bob haircut with straight bangs and a small yellow hair clip, dark brown eyes, light olive skin; mint green oversized t-shirt with a small paint-splash print, denim overall shorts over black tights, colorful sneakers, a stylus pen tucked behind her ear. Pose: has a brilliant idea, index finger up, eyes wide, big smile. Single character, full body, centered, plain pure white background, no other characters, no shadow on the ground, no text, no letters, no watermark. Style: modern flat vector cartoon illustration for a contemporary Italian middle-school computer science textbook: simple rounded geometric shapes, big round expressive eyes, small pink cheek dots, flat bright colors with very soft subtle shading, thin dark navy outlines, clean white background, friendly, playful and modern, no text, no letters, no numbers, no watermark.
```

## 11. `leo-sorpreso`
Riferimento: `riferimenti/leo.jpg`

```
Keep exactly the same character as in the reference image (same face, hair, clothes and colors). Leo, an 11-year-old small curious boy with messy spiky blond hair, blue eyes, light skin, a plaster on his nose; orange t-shirt with a small lightning bolt, olive green cargo shorts with many pockets, a screwdriver and a cable sticking out of his pockets, red sneakers. Pose: very surprised, mouth open, both hands on his cheeks, a little jump. Single character, full body, centered, plain pure white background, no other characters, no shadow on the ground, no text, no letters, no watermark. Style: modern flat vector cartoon illustration for a contemporary Italian middle-school computer science textbook: simple rounded geometric shapes, big round expressive eyes, small pink cheek dots, flat bright colors with very soft subtle shading, thin dark navy outlines, clean white background, friendly, playful and modern, no text, no letters, no numbers, no watermark.
```

## 12. `leo-cacciavite`
Riferimento: `riferimenti/leo.jpg`

```
Keep exactly the same character as in the reference image (same face, hair, clothes and colors). Leo, an 11-year-old small curious boy with messy spiky blond hair, blue eyes, light skin, a plaster on his nose; orange t-shirt with a small lightning bolt, olive green cargo shorts with many pockets, a screwdriver and a cable sticking out of his pockets, red sneakers. Pose: holding up an old computer circuit board in one hand and a screwdriver in the other, proud smile. Single character, full body, centered, plain pure white background, no other characters, no shadow on the ground, no text, no letters, no watermark. Style: modern flat vector cartoon illustration for a contemporary Italian middle-school computer science textbook: simple rounded geometric shapes, big round expressive eyes, small pink cheek dots, flat bright colors with very soft subtle shading, thin dark navy outlines, clean white background, friendly, playful and modern, no text, no letters, no numbers, no watermark.
```

## 13. `bug-lente`
Riferimento: `riferimenti/bug.jpg`

```
Keep exactly the same character as in the reference image (same face, hair, clothes and colors). Bug, a tiny cute robot ladybug made of shiny red tin with black round spots shaped like little screws, a round black head with two big glowing cyan LED eyes, two thin antennas with tiny green lights, six small metal legs, very expressive. Pose: holding a big magnifying glass with one front leg, looking through it with one giant eye, curious. Single character, full body, centered, plain pure white background, no other characters, no shadow on the ground, no text, no letters, no watermark. Style: modern flat vector cartoon illustration for a contemporary Italian middle-school computer science textbook: simple rounded geometric shapes, big round expressive eyes, small pink cheek dots, flat bright colors with very soft subtle shading, thin dark navy outlines, clean white background, friendly, playful and modern, no text, no letters, no numbers, no watermark.
```

## 14. `bug-ciao`
Riferimento: `riferimenti/bug.jpg`

```
Keep exactly the same character as in the reference image (same face, hair, clothes and colors). Bug, a tiny cute robot ladybug made of shiny red tin with black round spots shaped like little screws, a round black head with two big glowing cyan LED eyes, two thin antennas with tiny green lights, six small metal legs, very expressive. Pose: waving hello with one front leg, antenna lights glowing, cheerful. Single character, full body, centered, plain pure white background, no other characters, no shadow on the ground, no text, no letters, no watermark. Style: modern flat vector cartoon illustration for a contemporary Italian middle-school computer science textbook: simple rounded geometric shapes, big round expressive eyes, small pink cheek dots, flat bright colors with very soft subtle shading, thin dark navy outlines, clean white background, friendly, playful and modern, no text, no letters, no numbers, no watermark.
```

## 15. `bug-errore`
Riferimento: `riferimenti/bug.jpg`

```
Keep exactly the same character as in the reference image (same face, hair, clothes and colors). Bug, a tiny cute robot ladybug made of shiny red tin with black round spots shaped like little screws, a round black head with two big glowing cyan LED eyes, two thin antennas with tiny green lights, six small metal legs, very expressive. Pose: alarmed, antennas flashing red, one leg pointing forward as if saying 'stop, there is a mistake!'. Single character, full body, centered, plain pure white background, no other characters, no shadow on the ground, no text, no letters, no watermark. Style: modern flat vector cartoon illustration for a contemporary Italian middle-school computer science textbook: simple rounded geometric shapes, big round expressive eyes, small pink cheek dots, flat bright colors with very soft subtle shading, thin dark navy outlines, clean white background, friendly, playful and modern, no text, no letters, no numbers, no watermark.
```

## 16. `turi-chiede`
Riferimento: `riferimenti/turi.jpg`

```
Keep exactly the same character as in the reference image (same face, hair, clothes and colors). Signor Turi, a round jolly Sicilian granita seller aged about 55, bald head with a thick grey moustache, rosy cheeks; white short-sleeved shirt, red-and-white striped apron, white paper hat. Pose: holding a glass of lemon granita and a brioche, asking for help with a hopeful, slightly worried smile. Single character, full body, centered, plain pure white background, no other characters, no shadow on the ground, no text, no letters, no watermark. Style: modern flat vector cartoon illustration for a contemporary Italian middle-school computer science textbook: simple rounded geometric shapes, big round expressive eyes, small pink cheek dots, flat bright colors with very soft subtle shading, thin dark navy outlines, clean white background, friendly, playful and modern, no text, no letters, no numbers, no watermark.
```

## 17. `granitino-confuso`
Riferimento: `riferimenti/granitino.jpg`

```
Keep exactly the same character as in the reference image (same face, hair, clothes and colors). Granitino, a small retro kiosk robot shaped like a white and lemon-yellow box on two little wheels, a round glass dome head with two simple black dot eyes and a small smile shown on a screen, two bendy arms with spoon-shaped hands, a little lemon on top of the dome. Pose: confused, spinning on itself, lemon granita spilled from a cup in its spoon hand, question-mark-like swirl of steam above (no text). Single character, full body, centered, plain pure white background, no other characters, no shadow on the ground, no text, no letters, no watermark. Style: modern flat vector cartoon illustration for a contemporary Italian middle-school computer science textbook: simple rounded geometric shapes, big round expressive eyes, small pink cheek dots, flat bright colors with very soft subtle shading, thin dark navy outlines, clean white background, friendly, playful and modern, no text, no letters, no numbers, no watermark.
```

## 18. `granitino-serve`
Riferimento: `riferimenti/granitino.jpg`

```
Keep exactly the same character as in the reference image (same face, hair, clothes and colors). Granitino, a small retro kiosk robot shaped like a white and lemon-yellow box on two little wheels, a round glass dome head with two simple black dot eyes and a small smile shown on a screen, two bendy arms with spoon-shaped hands, a little lemon on top of the dome. Pose: proudly serving a perfect glass of lemon granita with a brioche on a small tray, happy eyes on the screen. Single character, full body, centered, plain pure white background, no other characters, no shadow on the ground, no text, no letters, no watermark. Style: modern flat vector cartoon illustration for a contemporary Italian middle-school computer science textbook: simple rounded geometric shapes, big round expressive eyes, small pink cheek dots, flat bright colors with very soft subtle shading, thin dark navy outlines, clean white background, friendly, playful and modern, no text, no letters, no numbers, no watermark.
```

## 19. `scena-apertura` (formato **3:2**)
Riferimenti: `zia_pina`, `nina`, `rocco`, `amira`, `leo`, `turi` (quante il modello ne accetta; almeno le facce dei ragazzi)

```
Keep exactly the same characters as in the reference images (same faces, hair, clothes). Zia Pina, a lively Sicilian woman aged about 68, short silver-grey hair styled in a neat bob, round red glasses, warm smile; colorful ceramic-patterned blouse with blue and yellow Sicilian majolica motifs, long dark teal skirt, a vintage floppy disk hanging as a pendant on her necklace. Nina, a 12-year-old creative girl with a short black bob haircut with straight bangs and a small yellow hair clip, dark brown eyes, light olive skin; mint green oversized t-shirt with a small paint-splash print, denim overall shorts over black tights, colorful sneakers, a stylus pen tucked behind her ear. Rocco, a 13-year-old tall thin thoughtful boy with neat short wavy red-brown hair, many freckles, light skin, square black glasses; navy blue sweater with a small white chess knight on the chest over a white collared shirt, grey chinos, brown shoes. Amira, a 12-year-old energetic girl with warm brown skin, dark curly hair in two puffy buns, dark eyes, big confident grin; purple hoodie with the sleeves pushed up, black joggers, white high-top sneakers, small headphones around her neck. Leo, an 11-year-old small curious boy with messy spiky blond hair, blue eyes, light skin, a plaster on his nose; orange t-shirt with a small lightning bolt, olive green cargo shorts with many pockets, a screwdriver and a cable sticking out of his pockets, red sneakers. Signor Turi, a round jolly Sicilian granita seller aged about 55, bald head with a thick grey moustache, rosy cheeks; white short-sleeved shirt, red-and-white striped apron, white paper hat. Scene: inside an old ceramics workshop in Taormina turned into a small tech studio: majolica tiles on the walls, shelves with colorful Sicilian ceramic plates next to old computers, cables and a 3D printer, a big window with a view of the sea and Mount Etna. Signor Turi enters holding a glass of lemon granita, the four kids and Zia Pina gather around a worktable with laptops, curious and excited. Wide horizontal illustration, aspect 3:2, no text, no letters, no watermark. Style: modern flat vector cartoon illustration for a contemporary Italian middle-school computer science textbook: simple rounded geometric shapes, big round expressive eyes, small pink cheek dots, flat bright colors with very soft subtle shading, thin dark navy outlines, clean white background, friendly, playful and modern, no text, no letters, no numbers, no watermark.
```
