# speaker: A = Adam, M = Mia. Spoken text written for text-to-speech.
D = {
 'ep00': [[('M','Babe, AI can write all the code. Why are you still learning Java?')],
          [('A','AI can write code, babe, but can it explain why the code is not working?')],
          [('M','Okay, Mister Future Software Engineer!'),('A','Exactly! Now let me fix this bug!')]],
 'ep01': [[('M','I opened Java and my first line is... that?! Too many words!'),('A','Relax. I brought coffee.')],
          [('A','J D K is where you write your code. J V M runs it, on Windows, Mac, anywhere. Write once, run anywhere.')],
          [('A','class is the box for your code. main is the front door, the program starts here. print line shows text on the screen.')],
          [('M','It is talking to me!'),('A','It is one print line.')],
          [('M','Challenge: print YOUR name! Answer tomorrow.')]],
 'ep02': [[('M','Now I want it to remember my coffee order.')],
          [('A','A variable is a labelled box. Name on the label, value inside.'),('M','Like my spice jars!')],
          [('A','String holds text. int holds whole numbers. double holds decimals. The equals sign puts the value in the box.')],
          [('M','Change cups to two hundred!'),('A','Then the shop closes.')],
          [('M','Challenge: store your age and your city, and print one sentence!')]],
 'ep03': [[('M','Five plus five is fifty-five?! Java cannot count!'),('A','Wait for it.')],
          [('A','With quotes, five is text, not a number. Text plus text sticks together.')],
          [('A','Whole numbers with whole numbers give whole numbers. Seven divided by two is three. The point five is thrown away.'),('M','Rude.'),('A','Make one a decimal, and you get three point five.')],
          [('M','So the type decides what you can do.'),('A','Yes.')],
          [('M','Challenge: what is ten divided by four? And ten divided by four point zero? Guess, then run it!')]],
 'ep04': [[('M','Eighty dollars, four people. Who pays what?')],
          [('A','Plus, minus, multiply, divide are normal. Percent gives the remainder, what is left over.')],
          [('A','bill divided by people is each share. bill percent people is the leftover. And n percent two equals one means the number is odd.'),('M','So percent is the leftover button!')],
          [('M','The bill splits perfectly! Because the remainder is zero!'),('A','You learned!')],
          [('M','Challenge: use percent to check if two thousand twenty six is divisible by four!')]],
}
# (adam top, mia top, mia scarf or None) - a different outfit every episode
LOOK = {
 'ep00': ('#2c3e66', '#e6cfae', None),
 'ep01': ('#3a3d44', '#2e7d5b', None),
 'ep02': ('#b8bcc4', '#8c2f45', None),
 'ep03': ('#3f5a3c', '#e8a5b5', '#f4efe8'),
 'ep04': ('#b88a5a', '#1c1c22', '#d8c3a5'),
}
