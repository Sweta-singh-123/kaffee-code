# Part 1 - Java Basics: scripts for Intro + Ep 1-12
Format per beat: **[time] Scene** - dialogue - on-screen text/code.
Characters: Adam (A), Mia (M). Prefix every AI prompt with the style prefix in style_and_characters.md.

---
## INTRO - "Why learn Java when AI can write it?" (35 s)
1. [0-6] Sofa. Adam types on his laptop. Mia leans in, holding her phone. M: "Babe, AI can write all the code. Why are you still learning Java?" - text: INTRO
2. [6-14] Adam closes the laptop slowly. A: "Because if AI writes it wrong, who finds the bug?" M: "...AI?" A: "AI wrote the bug." - text: AI writes. YOU decide.
3. [14-24] Mia pictures a calculator. M: "Like using a calculator, but still learning maths?" A: "Exactly. You must know if the answer is right." - text: Understand it. Check it. Own it.
4. [24-32] Both smile at the camera. A: "We start from zero. Slowly. One small idea a day." M: "And I'll ask the silly questions." - text: Java: zero to advanced, one Reel a day
5. [32-35] M: "Follow, so you don't miss Day 1!" - text: EP 1 TOMORROW

---
## EP 1 - Hello World (40 s)
Teaches: JDK, JVM, the main method, printing.
```java
public class Main {
    public static void main(String[] args) {
        System.out.println("Hello, World!");
    }
}
```
1. [0-6] M, nervous, laptop on her knees: "I opened Java and my first line is... that?! Too many words!" - text: EP 1 - HELLO WORLD
2. [6-16] A draws in the air two glowing boxes: JDK -> JVM. A: "JDK is where you write and compile. JVM runs it - on Windows, Mac, anywhere. Write once, run anywhere." - text: JDK writes. JVM runs.
3. [16-28] Code appears, each line lights up. A: "class is the box for your code. main is the front door - the program starts here. println shows text on the screen." - code above
4. [28-35] M presses Run. Screen: Hello, World! Confetti. M: "It's talking to me!" A: "It's one print line." - output: Hello, World!
5. [35-40] M: "Challenge: print YOUR name. Answer tomorrow!" - text: WRITE IT YOURSELF: print your name

---
## EP 2 - Variables (40 s)
Teaches: variables as labelled boxes.
```java
String name = "Mia";
int cups = 2;
double price = 15.5;
System.out.println(name + " ordered " + cups + " coffee");
```
Output: Mia ordered 2 coffee
1. [0-6] Answer to Ep 1 challenge (M's name printed). M: "Now I want it to remember my coffee order." - text: EP 2 - VARIABLES
2. [6-16] A places three labelled jars on the table: name, cups, price. A: "A variable is a labelled box. Name on the label, value inside." M: "Like my spice jars."
3. [16-28] Code on screen. A: "String holds text. int holds whole numbers. double holds decimals. The = puts the value in the box."
4. [28-35] Screen: Mia ordered 2 coffee. M: "Change cups to 200!" A: "Then the shop closes."
5. [35-40] Challenge: "Store your age and your city, print one sentence."

---
## EP 3 - Data types (40 s)
Teaches: int vs double vs String; integer division; "5" + 5.
```java
System.out.println("5" + 5);   // 55
System.out.println(5 + 5);     // 10
System.out.println(7 / 2);     // 3
System.out.println(7 / 2.0);   // 3.5
```
1. [0-6] M shows Adam the screen: "5 plus 5 is 55?! Java can't count!" - text: EP 3 - DATA TYPES
2. [6-16] A: "With quotes, 5 is text, not a number. Text plus text sticks together." Two toy blocks "5" and "5" snap together: 55.
3. [16-26] A: "Whole numbers with whole numbers give whole numbers. 7 divided by 2 is 3 - the 0.5 is thrown away." M: "Rude." A: "Make one a decimal: 7 / 2.0 is 3.5."
4. [26-35] Types shown as four cartoon boxes: int, double, boolean, String. M: "So the type decides what you can do." A: "Yes."
5. [35-40] Challenge: "What is 10 / 4 in Java? And 10 / 4.0? Guess, then run it."

---
## EP 4 - Operators (40 s)
Teaches: + - * / %, ++, comparison, && ||.
```java
int bill = 80, people = 4;
System.out.println(bill / people);   // 20
System.out.println(bill % people);   // 0
System.out.println(7 % 2 == 1);      // true (odd)
```
1. [0-6] Restaurant scene (they sit at a small cafe table with a bill). M: "Eighty, four people. Who pays what?" - text: EP 4 - OPERATORS
2. [6-16] A: "+ - * / are normal. % gives the remainder - what is left over." Slice of pizza leftover animation.
3. [16-28] Code. A: "bill / people is each share. bill % people is the leftover. And n % 2 == 1 means the number is odd." M: "So % is the leftover button."
4. [28-35] Waiter: "Bill splits perfectly!" M: "Because the remainder is 0!" A: "You learned!"
5. [35-40] Challenge: "Use % to check if 2026 is divisible by 4."

---
## EP 5 - User input with Scanner (40 s)
```java
import java.util.Scanner;
Scanner sc = new Scanner(System.in);
System.out.print("Name? ");
String name = sc.nextLine();
System.out.println("Hi " + name);
```
1. [0-6] M: "My program only talks. I want it to LISTEN!" - text: EP 5 - USER INPUT
2. [6-16] A: "Scanner is the program's ear. System.in means the keyboard." Cartoon ear on the screen.
3. [16-28] Code. A: "nextLine reads a line of text. nextInt reads a number." M types "Mia"; screen: Hi Mia.
4. [28-35] Joke: M types her whole life story; the program prints "Hi" plus it. A: "It only asked for your name."
5. [35-40] Challenge: "Ask two numbers and print their sum."

---
## EP 6 - if / else (40 s)
```java
int age = 17;
if (age >= 18) {
    System.out.println("Can vote");
} else {
    System.out.println("Not yet");
}
```
1. [0-6] Cafe door with a sign: "Open 9-5". M at the door: "Is it open? The program must decide!" - text: EP 6 - IF / ELSE
2. [6-16] A: "if checks a question. True - do this. Otherwise, do that." Road splitting in two.
3. [16-28] Code with age = 17. A: "17 is not >= 18, so the else part runs." Screen: Not yet.
4. [28-35] M changes age to 18: Can vote. M: "Birthday cheat code!"
5. [35-40] Challenge: "Print Pass if marks >= 40, otherwise Fail."

---
## EP 7 - switch (40 s)
```java
int day = 3;
switch (day) {
    case 1: System.out.println("Mon"); break;
    case 2: System.out.println("Tue"); break;
    case 3: System.out.println("Wed"); break;
    default: System.out.println("Other");
}
```
1. [0-6] M with a long weekly coffee menu: "Seven if-else blocks? My fingers hurt." - text: EP 7 - SWITCH
2. [6-16] A: "switch picks ONE choice from many, like a lift: press 3, go to floor 3." Lift buttons animation.
3. [16-28] Code. A: "break stops it. Without break, Java keeps falling into the next case!" Domino animation.
4. [28-35] M removes break; screen prints Wed and Other. M: "It fell through!" A: "Never forget break."
5. [35-40] Challenge: "Print the day name for numbers 1 to 7."

---
## EP 8 - for loop (40 s)
```java
for (int i = 1; i <= 5; i++) {
    System.out.println("5 x " + i + " = " + (5 * i));
}
```
1. [0-6] M writing "Hello" fifty times by hand. A: "Stop. You are a human printer." - text: EP 8 - FOR LOOP
2. [6-16] A: "A loop repeats. for has three parts: start, condition, step." Three signs: i = 1, i <= 5, i++.
3. [16-28] Code. Table appears: 5 x 1 = 5 ... 5 x 5 = 25 line by line.
4. [28-35] M: "Change 5 to 1000!" It prints a huge wall of text. M: "Okay, loops are powerful."
5. [35-40] Challenge: "Print the numbers 10 down to 1."

---
## EP 9 - while, break, continue (40 s)
```java
int secret = 7, guess = 0;
Scanner sc = new Scanner(System.in);
while (guess != secret) {
    guess = sc.nextInt();
}
System.out.println("You win!");
```
1. [0-6] Game night. M: "I'll guess your number until I get it!" - text: EP 9 - WHILE LOOP
2. [6-16] A: "while repeats as long as the condition is true. You use it when you do not know how many times."
3. [16-28] Code. M guesses 3, 5, 7. Screen: You win! A: "break exits a loop early. continue skips to the next turn."
4. [28-35] M gets it on the first try: "Beginner's luck!" A: "Suspicious."
5. [35-40] Challenge: "Print numbers 1 to 10, but skip 5 using continue."

---
## EP 10 - Methods (40 s)
```java
static int add(int a, int b) {
    return a + b;
}
System.out.println(add(3, 4));   // 7
```
1. [0-6] M copy-pasting the same bill code five times: "Why is this file so long?" - text: EP 10 - METHODS
2. [6-16] A: "A method is a recipe. Write it once, use it many times." Recipe card animation.
3. [16-28] Code. A: "static: ignore for now. int: it gives back a number. add is the name. a and b are what you give it. return hands the answer back."
4. [28-35] M calls add(3,4), add(10,20): 7, 30. M: "One recipe, many dishes!"
5. [35-40] Challenge: "Write a method that returns the bigger of two numbers."

---
## EP 11 - Arrays (40 s)
```java
int[] marks = {80, 90, 70, 85, 95};
System.out.println(marks[0]);          // 80
System.out.println(marks.length);      // 5
for (int m : marks) System.out.println(m);
```
1. [0-6] M with 5 separate sticky notes for 5 marks, one falls. M: "Five variables for five marks? Too many!" - text: EP 11 - ARRAYS
2. [6-16] A: "An array is a row of lockers with numbers. Same type, side by side." Locker animation.
3. [16-28] Code. A: "Numbering starts at 0, not 1. First locker is marks[0]. length tells how many." M: "Why 0?" A: "Don't ask. Just remember."
4. [28-35] M types marks[5]; screen: ArrayIndexOutOfBoundsException. A: "Locker 5 does not exist. Last one is 4."
5. [35-40] Challenge: "Find the highest mark in the array."

---
## EP 12 - Strings (40 s)
```java
String user = "Mia";
System.out.println(user.length());          // 5
System.out.println(user.toUpperCase());     // MIA
System.out.println(user.equals("Mia"));   // true
```
1. [0-6] A trying to log in with a wrong name. M: "It says username wrong, but it LOOKS right!" - text: EP 12 - STRINGS
2. [6-16] A: "A String is text, a chain of letters. charAt(0) gives the first letter, length() gives the count."
3. [16-28] Code. A: "To compare text use equals, not ==. == checks if it is the same object in memory, not the same words." M: "Ohhh."
4. [28-35] M: "And uppercase? Mia vs MIA?" A: "Different. Use equalsIgnoreCase to ignore case."
5. [35-40] Challenge: "Check if a word reads the same backwards (palindrome)."

---
End of Part 1. Part 2 (OOP, Ep 13-20) next.
