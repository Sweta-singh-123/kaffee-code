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
  {"prompt": 'Golden-hour sunlight pours through floor-to-ceiling windows into a modern open-plan living room with warm pendant lamps and a city view. Slow push-in on Adam on a grey sofa, typing Java code on his laptop. Mia, just home, tiptoes up behind the sofa and leans over his shoulder with a playful tilt of her head, one hand resting on his shoulder. Mia says in a teasing voice: "Babe, AI can write all the code. Why are you still learning Java?" Adam looks up at her with a confused smile. 7 seconds.',
   "caption": "INTRO"},
  {"prompt": 'Close-up with shallow depth of field, warm lamplight on his face, the laptop glow reflected in his eyes. Adam stops typing and turns toward her slowly with a confident smile and one raised eyebrow. Adam says playfully: "AI can write code, babe, but can it explain why the code is not working?" Cut to a side close-up of Mia: her eyes widen, then she bursts into warm laughter, her curls swaying. 7 seconds.',
   "caption": "AI can write code. Can it explain it?"},
  {"prompt": 'Medium shot from the front with soft golden backlight. Mia walks around the sofa carrying a wooden tray with two coffee mugs and a bowl of snacks, glances at his laptop, then back at him, grinning. Mia says: "Okay, Mister Future Software Engineer!" Adam takes a mug and says: "Exactly! Now let me fix this bug!" Both laugh together while the camera slowly pulls back. 7 seconds.',
   "caption": "Java: zero to advanced  -  EP 1 TOMORROW"},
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
 {"id": "follow", "title": "Follow video - new journey", "shots": [
  {"prompt": 'Mia waves at the camera, big warm smile, sofa, golden-hour window light. Mia says: "Hey guys! We are Adam and Mia, and today we are starting a brand new journey!" 6 seconds.',
   "caption": "NEW JOURNEY"},
  {"prompt": 'Adam holds a coffee cup up to the camera, calm and proud. Adam says: "One short Java episode, every single day. From zero, all the way to advanced. And then DSA." 8 seconds.',
   "caption": "Java: zero to advanced  -  1 episode a day"},
  {"prompt": 'Mia leans toward the camera, a little dramatic, hands open. Mia says: "Many of you watch our videos, but you do not like and you do not follow. Why?" Adam: "It takes one second." 9 seconds.',
   "caption": "Watching?  Like  +  Follow"},
  {"prompt": 'Mia presses her hands together, pleading but funny; Adam lifts the coffee cup. Mia says: "Every follow keeps us going!" Adam: "Every follow is coffee for the next episode." 7 seconds.',
   "caption": "Every follow = coffee for the next episode"},
  {"prompt": 'Both lean to the camera and point down at the follow button. Mia says: "So please, hit follow!" Adam: "And write the code yourself. See you in Episode five!" 6 seconds.',
   "caption": "FOLLOW @kaffeecode12  -  EP 5 NEXT"},
 ]},
 {"id": "ep05", "title": "Ep 5 - User input (Scanner)", "shots": [
  {"prompt": 'Mia on the sofa frowns at her laptop. Mia says: "My program only talks. I want it to LISTEN!" Adam walks in with coffee. 5 seconds.',
   "caption": "EP 5  -  USER INPUT"},
  {"prompt": 'Adam draws a glowing cartoon ear in the air. Adam says: "Scanner is the programs ear. System dot in means the keyboard." 7 seconds.',
   "caption": "Scanner = the program's ear"},
  {"prompt": 'Over-the-shoulder shot of the laptop, Adam explaining, Mia types her name. Adam says: "Example one. nextLine reads a line of text." Mia: "Hi Mia! It knows me!" 9 seconds.',
   "caption": "EXAMPLE 1:  nextLine() reads text",
   "code": 'Scanner sc = new Scanner(System.in);\nSystem.out.print("Name? ");\nString name = sc.nextLine();\nSystem.out.println("Hi " + name);   // Hi Mia'},
  {"prompt": 'Close-up of Mia typing two numbers, Adam pointing at the screen. Adam says: "Example two. nextInt reads a number." Mia: "Four plus six is ten." 8 seconds.',
   "caption": "EXAMPLE 2:  nextInt() reads a number",
   "code": 'int a = sc.nextInt();   // 4\nint b = sc.nextInt();   // 6\nSystem.out.println("Sum = " + (a + b));   // Sum = 10'},
  {"prompt": 'Mia looks confused at a blank result on screen, Adam holds up a finger. Adam says: "Common mistake. After nextInt, nextLine grabs the leftover Enter key. Add one extra nextLine." Mia: "Sneaky Enter key!" 11 seconds.',
   "caption": "MISTAKE:  nextInt() then nextLine() = empty!",
   "code": 'int age = sc.nextInt();\nsc.nextLine();   // eat the leftover Enter\nString city = sc.nextLine();'},
  {"prompt": 'Mia looks into the camera holding a notebook. Mia says: "Challenge: ask two numbers, and print their product! Answer tomorrow." Adam nods. 5 seconds.',
   "caption": "WRITE IT YOURSELF:  product of 2 numbers"},
 ]},
 {"id": "ep06", "title": "Ep 6 - if / else", "shots": [
  {"prompt": 'Cafe door with an Open 9 to 5 sign. Mia at the door looking at her laptop, puzzled. Mia says: "Is the cafe open? My program must decide!" 5 seconds.',
   "caption": "EP 6  -  IF / ELSE"},
  {"prompt": 'Adam draws a glowing road splitting into two paths in the air. Adam says: "if asks a question. True, do this. Otherwise, do that." 7 seconds.',
   "caption": "if = a question.  true: do this.  else: do that."},
  {"prompt": 'Over-the-shoulder laptop shot, Adam explaining, Mia changes the number and cheers. Adam says: "Seventeen is not eighteen or more, so else runs." Mia: "Birthday cheat code!" 9 seconds.',
   "caption": "EXAMPLE 1:  Not yet",
   "code": 'int age = 17;\nif (age >= 18) {\n    System.out.println("Can vote");\n} else {\n    System.out.println("Not yet");\n}'},
  {"prompt": 'Close-up on the screen, Adam pointing at three steps like stairs. Adam says: "Many choices? Use else if." Mia: "B is fine." 8 seconds.',
   "caption": "EXAMPLE 2:  else if  ->  B",
   "code": 'int marks = 72;\nif (marks >= 90) System.out.println("A");\nelse if (marks >= 60) System.out.println("B");\nelse System.out.println("C");'},
  {"prompt": 'Mia stares at a red error on the screen, Adam holds up two fingers then one finger. Adam says: "One equals puts a value in. Two equals compares." Mia: "Compile error. Got it." 10 seconds.',
   "caption": "MISTAKE:  = is not ==",
   "code": 'if (age = 18) { }   // ERROR\nif (age == 18) { }  // correct'},
  {"prompt": 'Mia looks into the camera holding a notebook. Mia says: "Challenge: print Pass if marks are forty or more, otherwise Fail!" 5 seconds.',
   "caption": "WRITE IT YOURSELF:  Pass or Fail"},
 ]},
 {"id": "ep07", "title": "Ep 7 - switch", "shots": [
  {"prompt": 'Mia with a long weekly coffee menu on her laptop, rubbing her fingers. Mia says: "Seven if else blocks? My fingers hurt." 5 seconds.',
   "caption": "EP 7  -  SWITCH"},
  {"prompt": 'Adam presses glowing lift buttons floating in the air. Adam says: "switch picks one choice from many. Press three, go to floor three." 6 seconds.',
   "caption": "switch = pick ONE from many"},
  {"prompt": 'Over-the-shoulder laptop shot. Adam says: "Day is three, so case three runs. break stops it there." Mia: "Neat and short!" 8 seconds.',
   "caption": "EXAMPLE 1:  Wed",
   "code": 'int day = 3;\nswitch (day) {\n    case 1: System.out.println("Mon"); break;\n    case 2: System.out.println("Tue"); break;\n    case 3: System.out.println("Wed"); break;\n    default: System.out.println("Other");\n}'},
  {"prompt": 'Close-up of a safety net under a floating coffee cup. Adam says: "default is the else of switch. No case matches, default runs." Mia: "A safety net." 7 seconds.',
   "caption": "EXAMPLE 2:  default = safety net"},
  {"prompt": 'Cartoon dominoes fall one after another across the coffee table, Mia watches amazed. Adam says: "Forget break, and Java falls through, like dominoes." Mia: "It fell through!" 10 seconds.',
   "caption": "MISTAKE:  no break  =  Wed, Thu, Other",
   "code": 'switch (3) {\n    case 3: System.out.println("Wed");   // no break!\n    case 4: System.out.println("Thu");\n    default: System.out.println("Other");\n}'},
  {"prompt": 'Mia looks into the camera. Mia says: "Challenge: print the day name for numbers one to seven!" 5 seconds.',
   "caption": "WRITE IT YOURSELF:  day names 1 to 7"},
 ]},
 {"id": "ep08", "title": "Ep 8 - for loop", "shots": [
  {"prompt": 'Mia writing Hello on paper again and again, a pile of papers, Adam leaning in the doorway. Adam says: "Mia, why are you writing Hello fifty times? Stop. You are a human printer." 6 seconds.',
   "caption": "EP 8  -  FOR LOOP"},
  {"prompt": 'Adam holds up three glowing signs in the air: i = 1, i <= 5, i++. Adam says: "A loop repeats. for has three parts. Start, condition, step." 8 seconds.',
   "caption": "for ( start ;  condition ;  step )"},
  {"prompt": 'Over-the-shoulder laptop shot, a table of numbers appears line by line. Adam says: "The five times table, line by line." Mia: "Change five to one thousand!" 8 seconds.',
   "caption": "EXAMPLE 1:  5 x 1 = 5 ... 5 x 5 = 25",
   "code": 'for (int i = 1; i <= 5; i++) {\n    System.out.println("5 x " + i + " = " + (5 * i));\n}'},
  {"prompt": 'Close-up: three floating numbers counting down 3, 2, 1, then a sum 15 glows. Adam says: "Count down with i minus minus. And add up one to five, fifteen." Mia: "Loops are powerful." 9 seconds.',
   "caption": "EXAMPLE 2:  countdown + sum = 15",
   "code": 'for (int i = 3; i >= 1; i--) {\n    System.out.println(i);   // 3 2 1\n}\nint sum = 0;\nfor (int i = 1; i <= 5; i++) sum += i;   // 15'},
  {"prompt": 'Mia looks at a screen showing 1 2 3 4, one number missing, then she gasps. Adam says: "Off by one. i less than five stops at four." Mia: "So close! One number missing!" 10 seconds.',
   "caption": "MISTAKE:  i < 5  stops at 4  (use i <= 5)",
   "code": 'for (int i = 1; i < 5; i++) { }    // 1 2 3 4\nfor (int i = 1; i <= 5; i++) { }   // 1 2 3 4 5'},
  {"prompt": 'Mia looks into the camera. Mia says: "Challenge: print the numbers ten down to one!" 5 seconds.',
   "caption": "WRITE IT YOURSELF:  10 down to 1"},
 ]},
]
