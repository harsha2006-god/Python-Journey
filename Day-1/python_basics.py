## 1. Introduction to Python

Python is a high-level, general-purpose programming language known for its simple and readable syntax.

It is widely used in:

- Software Development
- Web Development
- Data Science
- Artificial Intelligence
- Machine Learning
- Automation
- Scripting

Python is beginner-friendly because its syntax is relatively simple and easy to understand.

---

## 2. The `print()` Function

The `print()` function is used to display information on the screen.

### Example

```python
print("Harsha Vardhan")
````

**Output:**

```text
Harsha Vardhan
```

Anything written inside quotes is treated as a string.

---

## 3. Exponentiation

Python uses the `**` operator for exponentiation (raising a number to a power).

### Example

Instead of:

```text
2 × 2 × 2
```

we can write:

```python
print(2 ** 3)
```

**Output:**

```text
8
```

### More Examples

```python
print(5 ** 2)
print(10 ** 3)
```

**Output:**

```text
25
1000
```

**Key idea:** `a ** b` means "a raised to the power of b."

---

## 4. Strings

A string is a sequence of characters.

Strings can contain:

* Letters
* Numbers
* Spaces
* Symbols

Strings are usually written inside single quotes (`' '`) or double quotes (`" "`).

### Example

```python
name = "Harsha"
city = 'Nagercoil'

print(name)
print(city)
```

**Output:**

```text
Harsha
Nagercoil
```

Both single and double quotes can be used to create strings.

---

## 5. String Repetition

The `*` operator can be used to repeat a string multiple times.

### Example

```python
print("Harsha" * 3)
```

**Output:**

```text
HarshaHarshaHarsha
```

### Another Example

```python
print("Hi " * 5)
```

**Output:**

```text
Hi Hi Hi Hi Hi
```

**Key idea:** When `*` is used between a string and an integer, the string is repeated that many times.

---

## 6. Escape Characters

Escape characters are special characters that begin with a backslash (`\`).

One commonly used escape character is `\n`.

### `\n` — New Line

```python
print("Hello\nWorld")
```

**Output:**

```text
Hello
World
```

`\n` tells Python to move the output to a new line.

### Example

```python
print("Python\nProgramming")
```

**Output:**

```text
Python
Programming
```

---

## 7. Raw Strings

A raw string is created by placing `r` before the string.

Raw strings are useful when working with paths and strings containing backslashes.

### Normal String

```python
print("C:\docs\nair")
```

Here, `\n` is interpreted as a newline character.

**Output may appear as:**

```text
C:\docs
air
```

### Raw String

```python
print(r"C:\docs\nair")
```

**Output:**

```text
C:\docs\nair
```

The `r` tells Python to treat backslashes in the string literally rather than interpreting escape sequences such as `\n`.

**Key idea:** Raw strings are especially useful for Windows file paths and regular expressions.

---

## 8. Variables

A variable is a name that refers to a value.

### Example

```python
x = 3
y = 2

print(x + y)
```

**Output:**

```text
5
```

Here:

* `x` stores `3`
* `y` stores `2`
* `x + y` calculates their sum

Variables allow us to store and work with data in our programs.

---

## 9. Modifying Variable Values

The value stored in a variable can be changed.

### Example

```python
x = 9
y = 3

print(x + y)

x = 20

print(x + y)
```

**Output:**

```text
12
23
```

The variable `x` first stores `9` and is later changed to `20`.

---

## 10. Using Variables Inside `print()`

When a variable is passed directly to `print()`, Python displays the value stored in that variable.

### Example

```python
x = 10
print(x)
```

**Output:**

```text
10
```

### Important

```python
x = 10

print(x)
print("x")
```

**Output:**

```text
10
x
```

The first `print()` displays the value stored in `x`.

The second displays the character `x` because it is inside quotes.

---

## 11. String Concatenation

String concatenation means joining two or more strings together.

The `+` operator can be used to concatenate strings.

### Example

```python
name = "Harsha"
message = "rocks"

print(name + " " + message)
```

**Output:**

```text
Harsha rocks
```

### Important

The `+` operator behaves differently depending on the data type.

```python
x = 10
y = 20

print(x + y)
```

**Output:**

```text
30
```

But:

```python
x = "10"
y = "20"

print(x + y)
```

**Output:**

```text
1020
```

Here, `x` and `y` are strings, so Python joins them instead of performing numerical addition.

---

# 12. String Indexing

Indexing is used to access individual characters from a string.

Python uses **zero-based indexing**, meaning the first character has index `0`.

Consider:

```text
H A R S H A
0 1 2 3 4 5
```

### Example

```python
name = "HARSHA"

print(name[2])
```

**Output:**

```text
R
```

The character at index `2` is `R`.

### Index Positions

```text
String:  H  A  R  S  H  A
Index:   0  1  2  3  4  5
```

---

## 13. Negative Indexing

Python also supports negative indexing.

Negative indexing starts from the right side of the string.

```text
String:          H   A   R   S   H   A
Positive index:  0   1   2   3   4   5
Negative index: -6  -5  -4  -3  -2  -1
```

### Example

```python
name = "HARSHA"

print(name[-3])
```

**Output:**

```text
S
```

The negative index `-1` represents the last character.

```python
print(name[-1])
```

**Output:**

```text
A
```

---

# 14. String Slicing

Slicing is used to extract a portion of a string.

The general syntax is:

```python
string[start:stop]
```

The `start` index is included, while the `stop` index is excluded.

Consider:

```text
H  A  R  S  H  A
0  1  2  3  4  5
```

---

### Example 1 — `name[0:2]`

```python
name = "HARSHA"

print(name[0:2])
```

**Output:**

```text
HA
```

Python starts at index `0` and stops before index `2`.

---

### Example 2 — `name[1:5]`

```python
print(name[1:5])
```

**Output:**

```text
ARSH
```

The characters at indexes `1`, `2`, `3`, and `4` are selected.

---

### Example 3 — `name[:]`

```python
print(name[:])
```

**Output:**

```text
HARSHA
```

Leaving both `start` and `stop` empty selects the entire string.

---

## 15. Important String Concepts

| Concept           | Example              | Meaning                      |
| ----------------- | -------------------- | ---------------------------- |
| String            | `"Python"`           | Sequence of characters       |
| Repetition        | `"Hi" * 3`           | Repeats a string             |
| Concatenation     | `"Hello" + " World"` | Joins strings                |
| Indexing          | `"Python"[0]`        | Gets one character           |
| Negative Indexing | `"Python"[-1]`       | Gets character from the end  |
| Slicing           | `"Python"[1:4]`      | Gets a portion of a string   |
| Raw String        | `r"C:\docs"`         | Treats backslashes literally |
| New Line          | `\n`                 | Moves output to a new line   |

---

# 16. Key Takeaways

* Python is a high-level, general-purpose programming language.
* `print()` is used to display output.
* `**` is used for exponentiation.
* A string is a sequence of characters.
* Strings can be created using single or double quotes.
* `*` can repeat a string.
* `\n` is used to create a new line.
* `r` creates a raw string.
* Variables are used to store and reference values.
* `+` can be used for string concatenation.
* Python uses zero-based indexing.
* Negative indexing starts from the end of a string.
* Slicing extracts a portion of a string.
* In slicing, the start index is included and the stop index is excluded.

---

# 17. Practice Programs

### Practice 1 — Exponentiation

Write a program to calculate:

```text
2^5
```

### Practice 2 — String Repetition

Print your name 5 times using the `*` operator.

### Practice 3 — String Indexing

Given:

```python
name = "PYTHON"
```

Print:

* First character
* Third character
* Last character

### Practice 4 — String Slicing

Given:

```python
name = "HARSHA"
```

Print:

```text
HA
ARSH
HARSHA
```

using slicing.

### Practice 5 — Variables

Create two variables and print:

* Sum
* Difference
* Product

---



