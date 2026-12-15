# Style and characters (keep identical in every video)

## Characters (original, not copied from any creator)
- **Adam** - 28, software engineer. Tall, handsome, neatly styled short dark wavy hair, light stubble, warm brown eyes. Calm, a little proud. Usually on his laptop. Outfit changes every episode.
- **Mia** - 26, curious and witty. Strikingly beautiful, long glossy dark curly hair, hazel eyes, soft natural makeup, small gold hoop earrings, delicate necklace. Outfit changes every episode. Asks the questions, learns fast, and sometimes proves Adam wrong.
- **Setting:** a cosy modern apartment, sofa near a big window, soft daylight; sometimes night with a warm lamp.
- **Running joke:** Adam says "Easy!", then gets confused. Mia says "Say it in coffee terms."

## Seedance / AI video prompt prefix
Each episode has its own prefix with that episode's outfits. See the top of every episode in production/PROMPTS_ep00-04.md. Faces and hair stay the same; only the clothes change. Outfit list (cycles): see OUTFITS in production/episodes.py.
Use the same two character reference images as references in every clip so the faces stay the same.

## Voices (if the tool does not make them)
- Adam: warm male voice. Mia: bright female voice. Narration only when needed.
- Fallback: record them yourself, or tell me and I'll mix a local neural voice.

## Rules for being correct (you are learning too)
- Run every code example yourself before posting. If the output differs from the script, fix the script.
- Keep each code snippet to 6 lines or fewer so it fits on a phone screen.

## Step 0: make the two character reference images (do this once, in Higgsfield's image tool)
Make 3 pictures each (front, side, smiling), pick the best, and reuse them as the reference in EVERY video clip. Use a plain neutral top so the clothes can change per episode.

**Adam:** "Pixar-style 3D animated character, very handsome 28-year-old man, tall, neatly styled short dark wavy hair, light stubble, warm brown eyes, charming smile, simple plain white T-shirt, soft cinematic lighting, detailed skin and hair, shoulders-up portrait, neutral blurred cosy apartment background, vertical 9:16."

**Mia:** "Pixar-style 3D animated character, strikingly beautiful 26-year-old woman, long glossy dark curly hair, hazel eyes, soft natural makeup, small gold hoop earrings, delicate necklace, playful smile, simple plain white top, soft cinematic lighting, detailed skin and hair, shoulders-up portrait, neutral blurred cosy apartment background, vertical 9:16."

Tip: faces and hair stay the same in every episode so viewers recognise the characters; the outfit is what changes.
