## What's in this repository?

| File | What it does |
|---|---|
| `hello.py` | A program greets you. Asks for a name and prints `Hello, <name>!`. Spaces around the name are ignored. If nothing is left, the name is `stranger`. |
| `gate.py` | A login gate. The username must be exactly `admin` and password must match the exact `GATE_PASSWORD` environment variable, will print `access granted`. If the `GATE_PASSWORD` is not set or set to nothing no one should access even whatever is typed, and prints `gate is not configured`. Anything else should print `access denied` |
| `CHECKS.md` | Every check: input, expected output, and what I got. That is written based on the rules of the week, which were the runs of `hello.py` and `gate.py` output written before and after the code. |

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

Answer: Change the password and clean my repository using `git-filter-repo`.

## Find the insecure thing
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

   Answer: The `if password == "letmein":` which lets anyone in, and it has a hard coded password that can be seen in the git history, once pushed and made it public. The `print("Welcome to the admin panel.")` it is not aligned in `print("Password accepted.")`, that is why when I enter wrong password it will show me the `"Welcome to the admin panel".` The `password = input("Password: ")` making the `if password == "letmein":` true because a character was still typed on it.
3. What would an attacker have to do to get in?

    Answer: The attacker will use the `git log -p` after I pushed and make the repository public. The attacker can look for the hard coded password. The attacker can just put characters, any password, even space, or by pressing Enter, and can still access the admin panel.
4. Write the two `CHECKS.md` rows that would have caught the first problem.

    | Program | Input | Expected | Got |
    |---|---|---|---|
    | admin.py | password = `letmein` | `Password accepted.` and `Welcome to the admin panel.` | `Password accepted.` and `Welcome to the admin panel.` |
    | admin.py | password = `hello` | `Welcome to the admin panel.` | `Welcome to the admin panel.` |

## Limitations
* This project only follows the rules written on the Week 1, by creating `hello.py`, `gate.py`, and `CHECKS.md`. 

## AI use
* Claude - It explained concepts, gave hints, reviewed my code and my checks, guided me step by step, and helped organize my notes into this README. 

* Google - Search. I looked up the commands for setting up the project (Python, Git, and the terminal).

* ChatGPT - Translation. It helped me translate words I didn't understand to my own language, so I could follow the instructions and explanations better.

* Code and checked by me - It did not write my code. I wrote `hello.py` and `gate.py` myself. I used and read the links on the week's stuck area.