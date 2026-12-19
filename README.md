## What's in this repository?

| File | What it does |
|---|---|
| `hello.py` | A program greets you. Asks for a name and prints `Hello, <name>!`. Spaces around the name are ignored. If nothing is left, the name is `stranger`. |
| `gate.py` | A login gate. The username must be exactly `admin` and password must match the exact `GATE_PASSWORD` environment variable, will print `access granted`. If the `GATE_PASSWORD` is not set or set to nothing no one should access even whatever is typed, and prints `gate is not configured`. Anything else should print `access denied` |
| `CHECKS.md` | Every check: input, expected output, and what I got. That is written based on the rules of the week, which were the runs of `hello.py` and `gate.py` output written before and after the code. |
| `admin.py` | A small admin code, it is given and not fixed. With the right password it prints `Password accepted.` and `Welcome to the admin panel.`, with a wrong one it prints `Welcome to the admin panel.`. It is insecure on purpose: see "Find the insecure thing". |

## How to run?

Set the terminal to `Git Bash` so every command works as written.

Only Python 3.12 is needed.

    $ py -3.12 -m venv .venv
    $ source .venv/Scripts/activate
    $ python --version
    Python 3.12.0

Create .gitignore has .venv/ in it before first commit.

    $ echo ".venv/" >> .gitignore

For running `hello.py`: Use this command.
 
    $ python hello.py

For running `gate.py`: With `GATE_PASSWORD` environment variable, use this command. 
    
    $ GATE_PASSWORD=example-only-1 python gate.py

For running `gate.py`: Set to nothing `GATE_PASSWORD` environment variable, use this command.

    $ GATE_PASSWORD= python gate.py

For running `gate.py`: Not set `GATE_PASSWORD` environment variable, use this command.

    $ python gate.py

For running `admin.py`: Use this command.

    $ python admin.py

## What went wrong during setup, and how I fixed it.

| Problem | What happened | Fix |
|---|---|---|
| Wrong Python version | `python --version` showed 3.14.7, but the task needs 3.12. I installed from python.org (the "Python install manager"). It showed 3.15.2 afterwards, because I thought "update" meant 3.12. | Made a virtual environment with 3.12: `py -3.12 -m venv .venv`, then `source .venv/Scripts/activate`. Now `python --version` shows 3.12.0. |
| Wrong email set up | I set my personal email instead of private no reply address, which should be `ID+username@users.noreply.github.com` address. | Go to github, open github settings, look for emails, then turn on the "Keep my email addresses private", copy the `ID+username@users.noreply.github.com` address. Run `git config --global user.email "ID+username@users.noreply.github.com"`, and run `git config user.email` to check. |


Git needed no fix: `git --version` answered.

## The password is still in my history.

**Which command found it, and what did it show? Paste the lines.**

Answer: Using `git log -p` shows every commit and the lines that changed.

The password was added in the step 5 commit:

    commit ff6beadfea5eff99104d732d3de0e7bbaa5f27aa
    Author: username <ID+username@users.noreply.github.com>
    Date:   Tue Dec 15 00:40:19 2026 +0800

        gate.py, step 5 wrong way code

    diff --git a/gate.py b/gate.py
    new file mode 100644
    index 0000000..4ca7f34
    --- /dev/null
    +++ b/gate.py
    @@ -0,0 +1,8 @@
    +print ("Username:")
    +username = input()
    +print ("Password:")
    +password = input()
    +if username == "admin" and password == "not-a-real-password":
    +    print ("access granted")
    +else:
    +    print ("access denied")
    \ No newline at end of file


It was removed in the step 6 commit, but the old line still shows:

    commit 1e0adac8e746f5d1c6d087cc3d64fa1e6e151724 (HEAD -> master)
    Author: username <ID+username@users.noreply.github.com>
    Date:   Thu Dec 17 01:27:03 2026 +0800

        gate.py, step 6 right way code

    diff --git a/gate.py b/gate.py
    index 4ca7f34..5e2f40c 100644
    --- a/gate.py
    +++ b/gate.py
    @@ -1,8 +1,14 @@
    -print ("Username:")
    +import os
    +expected_password = os.environ.get("GATE_PASSWORD", "")
    +
    +print ("Username: ")
    username = input()
    -print ("Password:")
    +print ("Password: ")
    password = input()
    -if username == "admin" and password == "not-a-real-password":
    -    print ("access granted")
    +
    +if not expected_password:                      
    +    print("gate is not configured")             
    +elif username == "admin" and password == expected_password:          
    +    print("access granted")
    else:
    -    print ("access denied")
    \ No newline at end of file
    +    print("access denied")
    \ No newline at end of file

**If it were a real password in a public repository, who could read it, and since when?**

Answer: Everyone who can access or clone my repository, since the day I push it and make it public.

**What would you do about it? Deleting the file or the commit is not the answer. Say the one step that actually makes a leaked password safe.**

Answer: Change the password.

## Find the insecure thing.
Someone wrote this to protect an admin page:

```python
password = input("Password: ")

if password == "letmein":
    print("Password accepted.")
print("Welcome to the admin panel.")
```

1. What does it print with the right password? With a wrong one? Work it out
   first, then run it.
   
   Answer: When the password is right it prints "Password accepted." and let anyone who tries to go on the admin panel, which shows "Welcome to the admin panel". Even when the password is wrong, it still lets anyone in who tries to enter the admin panel. It doesn't show the "Password accepted", but it directs to the admin panel and shows "Welcome to the admin panel".

2. There are two problems. One lets anyone in. The other is the mistake you
   made on purpose in step 5. Which lines, and why?

   Answer:
   
   Problem 1: The `print("Welcome to the admin panel.")` is not aligned in `print("Password accepted.")`, that is why when I enter wrong password it will show me the `"Welcome to the admin panel".`
   
   Problem 2: The `if password == "letmein":` has a hard coded password that can be seen in the git history, once pushed and made it public.

3. What would an attacker have to do to get in?

    Answer: The attacker will just press Enter, and can still access the admin panel.

4. Write the two `CHECKS.md` rows that would have caught the first problem.

    | Program | Input | Expected | Got |
    |---|---|---|---|
    | admin.py | password = `letmein` | `Password accepted.` and `Welcome to the admin panel.` | `Password accepted.` and `Welcome to the admin panel.` |
    | admin.py | password = `hello` | no `Password accepted.` and no `Welcome to the admin panel.` | `Welcome to the admin panel.` |
    | admin.py | password (just press enter) | no `Password accepted.` and no `Welcome to the admin panel.` | `Welcome to the admin panel.` |
    | admin.py | password (spaces only) | no `Password accepted.` and no `Welcome to the admin panel.` | `Welcome to the admin panel.` |

## Question on Step 6.
**What would this version do without the `gate is not configured` rule, if someone forgot to set the variable and pressed Enter at the password prompt?**

Answer: Without the rule, if `GATE_PASSWORD` is not set and someone types `admin` and then presses Enter as password without typing anything, the result is `access granted`, because `expected_password` holds an empty string, the typed password is an empty string too, which will make username and password both true.

| Program | Input | Expected | Got |
|---|---|---|---|
| gate.py (without the rule) | GATE_PASSWORD not set, username = `admin`, password (just press Enter) | `gate is not configured` | `access granted` |

## Defense, in writing, for hello.py and gate.py.
### `hello.py`
```python
if name := name.strip():
```
a) Which check fails if this line is wrong?

Answer: If `.strip()` were missing, the Ada with spaces before and after will print spaces before and after her name, which will look like this `"Hello,   Ada  !"`. Pressing spaces will print only spaces, that looks like this `"Hello,    !"`.

| Program | Input | Expected | Got |
|---|---|---|---|
| hello.py | `  Ada  ` | `Hello, Ada!` |`Hello, Ada!`|
| hello.py | (only spaces) | `Hello, stranger!` |`Hello, stranger!`|

b) What does it do on empty input?

Answer: When I press Enter, `input()` returns an empty string `""`, and `.strip()` leaves it as `""`. The `:=` saves that value in `name` and tests it at the same time. An empty string counts as false, so the `if` doesn't run, then `else` prints `"Hello, stranger!"`.

c) Is the README about it still true?

Answer: Yes, because it is written on README that spaces around the name are ignored, which is why the `.strip()` exist.


### `gate.py`
```python
if not expected_password:
```
a) Which check fails if this line is wrong?

Answer: If this line fails, it will not print `"gate is not configured"`. The `GATE_PASSWORD=` will print `access granted`, since the `GATE_PASSWORD` is not set and not equal to the `expected_password`. It will read nothing and prints access denied. If pressing the Enter only it will print `access granted` and making the `""` true.

| Program | Input | Expected | Got |
|---|---|---|---|
| gate.py | GATE_PASSWORD not set (use python gate.py), username = `admin`, password (just press Enter) |`gate is not configured`|`gate is not configured`|
| gate.py | GATE_PASSWORD set to nothing (use GATE_PASSWORD=), username = `admin`, password (just press Enter)  |`gate is not configured`|`gate is not configured`|

b) What does it do on empty input?

Answer: If `GATE_PASSWORD` is not set, the `os.environ.get("GATE_PASSWORD", "")` returns to `""` because it has nothing `GATE_PASSWORD=` returns, also to `""` cause nothing in it. So the `expected_password` is an empty string and will be false, the `not` making it true. If the `if` runs, `gate is not configured` will print, and `elif` and `else` will run. 

c) Is the README about it still true?

Answer: Yes, because if the  `GATE_PASSWORD` is not set or nothing, no one can enter the login gate. It will show `gate is not configured`. An exact username and password with a set `GATE_PASSWORD` can enter, if wrong then `access denied`.


Explain what := does.

Answer: `:=` stores a value and returning or giving back the value inside the `if`.

## Limitations
* This project only follows the rules written on the Week 1, by creating `hello.py`, `gate.py`, and `CHECKS.md`. 
* This project's password is saved on my shell history. Using Git Bash, it saves the commands and password inputed on it. A real system would keep it in a safe file.

## AI use
* Claude - It explained concepts, gave hints, reviewed my code and my checks, guided me step by step, and helped organize my notes into this README. 

* Google - Search. I looked up the commands for setting up the project (Python, Git, and the terminal).

* ChatGPT - Translation. It helped me translate words I didn't understand to my own language, so I could follow the instructions and explanations better.

* Code and checked by me - It did not write my code. I wrote `hello.py` and `gate.py` myself. I used and read the links on the week's stuck area.