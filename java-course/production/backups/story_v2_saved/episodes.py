"""Single source of truth for episodes 0-4: prompts, captions, code cards."""

BASE = ("Pixar-style 3D animation, warm soft natural light, modern open-plan living room, golden-hour window light, warm pendant lamps, city view at dusk, cinematic shallow depth of field, expressive faces, smooth camera, "
        "vertical 9:16, natural voices with subtle room sound and light comedic music. Do NOT show any text, subtitles or "
        "captions in the picture. Characters (use the reference images, keep faces and hair identical): "
        "Adam, 28, tall and handsome, neatly styled short dark wavy hair, light stubble, warm brown eyes, charming smile. "
        "Mia, 26, strikingly beautiful, long glossy dark curly hair, hazel eyes, soft natural makeup, small gold hoop earrings, delicate necklace. ")

# A different smart, stylish outfit for every episode (faces/hair stay the same). Cycles after the list ends.
OUTFITS = [
    ("fitted navy knit sweater over a white collared shirt, dark jeans", "cream silk blouse under a fitted camel blazer, tailored trousers"),
    ("charcoal fine-knit turtleneck, dark jeans", "emerald green knit cardigan over a white top, high-waist jeans"),
    ("light grey blazer over a white T-shirt, slim chinos", "burgundy wrap blouse with a light denim jacket"),
    ("dark green henley under a tan suede jacket", "soft pink sweater with a white trench coat draped on her shoulders"),
    ("camel overcoat over a black sweater", "black turtleneck with a beige trench coat and a silk scarf"),
    ("white linen shirt with rolled sleeves, beige trousers", "pastel blue satin shirt, white trousers"),
    ("navy bomber jacket over a grey hoodie", "oversized cream knit sweater, leather skirt"),
]

def outfit(i):
    a, m = OUTFITS[i % len(OUTFITS)]
    return f"Outfits this episode: Adam wears {a}. Mia wears {m}. "

def prefix_for(ep_id):
    n = int(ep_id.replace('ep', ''))
    return BASE + outfit(n)

PREFIX = BASE  # kept for compatibility; use prefix_for(ep_id) for the full prefix

EPISODES = [
 {"id": "ep00", "title": "Intro - Why learn Java when AI can write it?", "shots": [
  {"prompt": 'Close-up through the windshield of a navy convertible driving along a sunlit city street at golden hour, shallow depth of field. Mia, hands on the steering wheel and sunglasses pushed up into her wavy hair, gives a small guilty smile and glances at her phone. She mutters under her breath: "Please do not check the code yet." Her eyes dart to the rear-view mirror. 5 seconds.',
   "caption": "INTRO"},
  {"prompt": 'Wide slow tracking shot of a modern house with a wooden front door at golden hour. Mia steps out of the convertible holding a cardboard tray with two coffees and a box of cookies, takes a deep breath, fixes her hair, puts on an extra-sweet smile and walks through the front door. No dialogue. 5 seconds.',
   "caption": "Golden hour. Big secret."},
  {"prompt": 'Warm living room in the evening with pendant lamps and city lights outside. Adam sits on a grey sofa coding in Java on his laptop with a happy, peaceful face. Mia tiptoes up behind him and massages his shoulders, her head tilted sweetly. Mia says softly: "You work so hard, babe." Adam closes his eyes with a smile and says: "Why are you being so nice today?" 5 seconds.',
   "caption": "Why so nice?"},
  {"prompt": 'Medium shot in the same warm living room. Mia sets the coffees and cookies on the table, smiling a little too widely, and says: "No reason! The AI just helped me with one tiny little thing." Adam\'s smile slowly fades. He opens his eyes and looks at the laptop screen, whose glow turns from blue to red. 5 seconds.',
   "caption": "AI helped a little..."},
  {"prompt": 'Close-up of Adam\'s shocked face lit red by the laptop, his eyebrows shooting up. Adam says: "Mia... what did the AI do to my code?!" Behind him Mia shrinks into the sofa cushion, biting her lip with an innocent, guilty smile. The camera slowly pushes in. 5 seconds.',
   "caption": "Always READ the code AI writes.  Java: EP 1 TOMORROW"},
 ]},
 {"id": "ep01", "title": "Ep 1 - Hello World", "shots": [
  {"prompt": 'Mia on the sofa with a laptop on her knees, looking nervous at the screen. She says: "I opened Java and my first line is... that?! Too many words!" Adam walks in with two cups of coffee. 6 seconds.',
   "caption": "EP 1  -  HELLO WORLD"},
  {"prompt": 'Adam sits beside her and draws two glowing boxes in the air with his finger, connected by an arrow, soft magical light. Adam says: "JDK is where you write your code. JVM runs it, on Windows, Mac, anywhere. Write once, run anywhere." 9 seconds.',
   "caption": "JDK writes.  JVM runs."},
  {"prompt": 'Over-the-shoulder shot of Adam pointing at the laptop screen (screen content is soft and blurred), explaining while Mia listens closely. Adam says: "class is the box for your code. main is the front door, the program starts here. println shows text on the screen." 10 seconds.',
   "caption": "class = box.  main = start.  println = show.",
   "code": 'public class Main {\n    public static void main(String[] args) {\n        System.out.println("Hello, World!");\n    }\n}'},
  {"prompt": 'Mia presses a key, the laptop glows, tiny confetti flies in the air, she jumps with joy. Mia says: "It is talking to me!" Adam, deadpan: "It is one print line." 7 seconds.',
   "caption": "Output:  Hello, World!"},
  {"prompt": 'Mia looks into the camera holding up one finger. Mia says: "Challenge: print YOUR name! Answer tomorrow." Adam nods behind her, sipping coffee. 5 seconds.',
   "caption": "WRITE IT YOURSELF:  print your name"},
 ]},
 {"id": "ep02", "title": "Ep 2 - Variables", "shots": [
  {"prompt": 'Mia and Adam on the sofa. Mia proudly shows the laptop screen (blurred) with her name printed. Mia says: "Now I want it to remember my coffee order." Adam smiles. 6 seconds.',
   "caption": "EP 2  -  VARIABLES"},
  {"prompt": 'Adam places three small labelled glass jars on the coffee table, each with a glowing label, like spice jars. Adam says: "A variable is a labelled box. Name on the label, value inside." Mia: "Like my spice jars!" 9 seconds.',
   "caption": "Variable = a labelled box"},
  {"prompt": 'Over-the-shoulder shot of the laptop (screen softly blurred), Adam pointing while explaining. Adam says: "String holds text. int holds whole numbers. double holds decimals. The equals sign puts the value in the box." 10 seconds.',
   "caption": "String = text   int = whole   double = decimal",
   "code": 'String name = "Mia";\nint cups = 2;\ndouble price = 15.5;\nSystem.out.println(name + " ordered " + cups + " coffee");'},
  {"prompt": 'Mia grins mischievously and types fast. She says: "Change cups to two hundred!" Adam, panicking with a wry smile: "Then the shop closes." 6 seconds.',
   "caption": "Output:  Mia ordered 2 coffee"},
  {"prompt": 'Mia looks into the camera. Mia says: "Challenge: store your age and your city, and print one sentence!" Adam gives a thumbs up. 5 seconds.',
   "caption": "WRITE IT YOURSELF:  age + city"},
 ]},
 {"id": "ep03", "title": "Ep 3 - Data types", "shots": [
  {"prompt": 'Mia stares at the laptop screen in shock, then turns the laptop to Adam. Mia says: "Five plus five is fifty-five?! Java cannot count!" Adam tries not to laugh. 6 seconds.',
   "caption": "EP 3  -  DATA TYPES"},
  {"prompt": 'Close-up on the coffee table: two wooden toy blocks with the number 5 on them snap together into one block. Adam says: "With quotes, 5 is text, not a number. Text plus text sticks together." 8 seconds.',
   "caption": '"5" + 5  =  55'},
  {"prompt": 'Over-the-shoulder shot of the laptop (screen softly blurred). Adam explains calmly. Adam says: "Whole numbers with whole numbers give whole numbers. Seven divided by two is three. The point five is thrown away." Mia: "Rude." Adam: "Make one a decimal, and you get three point five." 12 seconds.',
   "caption": "int / int  =  int",
   "code": 'System.out.println("5" + 5);   // 55\nSystem.out.println(5 + 5);     // 10\nSystem.out.println(7 / 2);     // 3\nSystem.out.println(7 / 2.0);   // 3.5'},
  {"prompt": 'Four cute cartoon boxes float in the air above the table labelled by shape: a whole-number box, a decimal box, a text box, a yes/no switch box. Mia says: "So the type decides what you can do." Adam: "Yes." 7 seconds.',
   "caption": "int   double   String   boolean"},
  {"prompt": 'Mia looks into the camera holding a notebook. Mia says: "Challenge: what is ten divided by four? And ten divided by four point zero? Guess, then run it!" 6 seconds.',
   "caption": "WRITE IT YOURSELF:  10 / 4  and  10 / 4.0"},
 ]},
 {"id": "ep04", "title": "Ep 4 - Operators", "shots": [
  {"prompt": 'Cosy cafe table. Adam and Mia sit across from each other, a restaurant bill on the table, a waiter in the background. Mia frowns at the bill: "Eighty dollars, four people. Who pays what?" 6 seconds.',
   "caption": "EP 4  -  OPERATORS"},
  {"prompt": 'Close-up of a pizza on the table. Adam cuts it and points at the leftover slice. Adam says: "Plus, minus, multiply, divide are normal. Percent gives the remainder, what is left over." 8 seconds.',
   "caption": "%  =  the leftover"},
  {"prompt": 'Over-the-shoulder shot of the laptop on the cafe table (screen softly blurred). Adam explains while Mia nods. Adam says: "bill divided by people is each share. bill percent people is the leftover. And n percent 2 equals 1 means the number is odd." Mia: "So percent is the leftover button!" 12 seconds.',
   "caption": "/ = share    % = leftover    % 2 == 1 = odd",
   "code": 'int bill = 80, people = 4;\nSystem.out.println(bill / people);   // 20\nSystem.out.println(bill % people);   // 0\nSystem.out.println(7 % 2 == 1);      // true (odd)'},
  {"prompt": 'The friendly waiter smiles and says: "The bill splits perfectly!" Mia, excited: "Because the remainder is zero!" Adam, proud: "You learned!" 6 seconds.',
   "caption": "remainder 0  =  splits perfectly"},
  {"prompt": 'Mia looks into the camera with a cheeky smile. Mia says: "Challenge: use percent to check if 2026 is divisible by four!" 5 seconds.',
   "caption": "WRITE IT YOURSELF:  2026 % 4"},
 ]},
]
