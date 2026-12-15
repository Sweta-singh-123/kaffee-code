# Java from Zero to Advanced - Series Roadmap v2 ("Adam & Mia Learn Java")
**Goal:** make the videos AND learn Java yourself. AI can write code, but you must understand it and write it yourself. Every episode ends with a "Write it yourself" challenge.
**Coverage promise:** nothing skipped. Every topic below is a full episode (or two if big). Order = dependency order, so no episode uses something not yet taught.

## Episode rhythm v2 (45-60 s, 6 shots; richer than v1)
1. Hook (funny problem)  2. Real-life idea  3. Example 1 (simplest)  4. Example 2 (a little harder / different case)  5. COMMON MISTAKE + the error message people see  6. Recap in one line + Write-it-yourself challenge (answer next episode).
Rule: every episode shows at least 2 runnable examples and 1 mistake. Run every snippet in your IDE before posting.

## Part 0 - Getting started (Ep 1-4)
1 What is Java, JDK vs JRE vs JVM, why it is everywhere - 2 Install JDK + IntelliJ/VS Code, compile & run from terminal (javac / java) - 3 Hello World line by line, comments, how a program is structured - 4 Errors: compile-time vs runtime vs logic errors, reading error messages

## Part 1 - Basics (Ep 5-26)
5 Variables - 6 Naming rules and conventions (camelCase, constants with final) - 7 Primitive types (int, long, short, byte, double, float, char, boolean) - 8 Type casting (widening/narrowing, int to double, char to int) - 9 Strings basics - 10 Arithmetic operators, / and % - 11 Increment/decrement, compound assignment (+=) - 12 Relational + logical operators (&&, ||, !) - 13 Operator precedence - 14 User input with Scanner (nextInt, nextLine trap) - 15 if / else - 16 else-if ladder + nested if - 17 Ternary operator - 18 switch (old style) - 19 switch expressions (modern) - 20 for loop - 21 while and do-while - 22 break, continue, labels - 23 Nested loops (patterns: star triangle) - 24 Math class (pow, sqrt, round, random, max, min) - 25 Random numbers + a number-guessing game (mini project) - 26 Part 1 recap quiz + mini project: ATM menu

## Part 2 - Methods, arrays, strings in depth (Ep 27-40)
27 Methods (parameters, return) - 28 Method overloading - 29 Variable scope (local vs global) - 30 Pass-by-value (the big confusion) - 31 Varargs - 32 Recursion (factorial, fibonacci) - 33 Arrays (create, index, length, ArrayIndexOutOfBounds) - 34 Loop over arrays + enhanced for - 35 Arrays utility (sort, copy, fill, toString, binarySearch) - 36 2D arrays - 37 String methods (length, charAt, substring, indexOf, split, trim) - 38 String comparison (== vs equals), immutability, string pool - 39 StringBuilder - 40 Text formatting (printf, String.format) + char methods

## Part 3 - Object-Oriented Programming (Ep 41-60)
41 Classes and objects - 42 Fields and methods - 43 Constructors - 44 this keyword - 45 Memory: stack vs heap, references, null, NullPointerException - 46 Encapsulation (private, getters/setters) - 47 Access modifiers (public/protected/default/private) + packages - 48 static (fields, methods, blocks) - 49 final (variables, methods, classes) - 50 Inheritance + super - 51 Method overriding + @Override - 52 Polymorphism (upcasting, dynamic dispatch) - 53 Abstract classes - 54 Interfaces (default and static methods) - 55 Abstract class vs interface - 56 Object class: toString, equals, hashCode - 57 Inner, nested, anonymous classes - 58 Enums - 59 Composition vs inheritance (has-a vs is-a) - 60 Records + immutability

## Part 4 - Exceptions, Collections, Generics (Ep 61-80)
61 Exceptions: try/catch/finally - 62 Multiple catch, throw vs throws - 63 Checked vs unchecked, custom exceptions - 64 try-with-resources - 65 Wrapper classes + autoboxing - 66 Collections framework map (overview) - 67 ArrayList - 68 LinkedList - 69 Iterator + safe removal (ConcurrentModificationException) - 70 HashMap - 71 HashSet / LinkedHashSet / TreeSet - 72 TreeMap + sorting maps - 73 Stack, Queue, Deque, PriorityQueue - 74 Comparable vs Comparator - 75 Collections utility class - 76 Generics (classes, methods, bounded) - 77 Wildcards (? extends / ? super) - 78 Date and time API (LocalDate, LocalDateTime, Duration) - 79 File I/O (Files, BufferedReader, write/read) - 80 Regex basics + String.matches

## Part 5 - Modern & Advanced Java (Ep 81-105)
81 Lambdas - 82 Functional interfaces (Predicate, Function, Consumer, Supplier) - 83 Method references - 84 Streams: filter/map/collect - 85 Streams: reduce, sorted, groupingBy, flatMap - 86 Optional - 87 var, text blocks, switch patterns, sealed classes - 88 Threads: Thread and Runnable - 89 Thread lifecycle, sleep, join - 90 synchronized + race conditions - 91 volatile, atomic variables, deadlock - 92 ExecutorService + Callable + Future - 93 CompletableFuture - 94 Concurrent collections - 95 JVM memory + garbage collection - 96 Reflection + annotations (custom annotation) - 97 Serialization + JSON basics - 98 Logging (java.util.logging / SLF4J) - 99 Maven / Gradle basics - 100 JUnit testing + Mockito intro - 101 JDBC: talk to a database (SQL basics) - 102 Intro to Spring Boot: REST API - 103 Design patterns (Singleton, Factory, Builder, Strategy, Observer) - 104 SOLID principles - 105 Final mini project: Order app (uses everything)

## After Java: DSA series (same couple, same style)
Big-O -> Arrays -> Two pointers -> Sliding window -> Strings -> Linked list -> Stack -> Queue -> Recursion -> Sorting (bubble, merge, quick) -> Binary search -> HashMap patterns -> Trees -> Traversals -> Heaps -> Graphs (BFS, DFS) -> DP basics -> Greedy -> Backtracking -> Interview patterns. Each: brute force first (Mia), better way (Adam), solve-it-yourself problem.

## Note on numbering
Already rendered: Intro, and Ep 1-4 in the OLD v1 numbering (Hello World, Variables, Data types, Operators). They still fit as v2 Ep 3, 5, 7, 10 content. Going forward new episodes follow v2 order and rhythm.
