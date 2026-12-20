## Section 1. What it must do
### `hello.py`

| Program | Input | Expected | Got |
|---|---|---|---|
| hello.py | `Ada` | `Hello, Ada!` | `Hello, Ada!` |
| hello.py | `Grace Hopper` | `Hello, Grace Hopper!` | `Hello, Grace Hopper!` |

### `gate.py`
| Program | Input | Expected | Got |
|---|---|---|---|
| gate.py | GATE_PASSWORD = `example-only-1`, username = `admin`, password = `example-only-1` |`access granted`|`access granted`|
| gate.py | GATE_PASSWORD = `example-only-1`, username = `admin`, password = `hello` |`access denied`|`access denied`|


## Section 2. Awkward Inputs
### `hello.py`

| Program | Input | Expected | Got |
|---|---|---|---|
| hello.py | `  Ada  ` | `Hello, Ada!` |`Hello, Ada!`|
| hello.py | (just press Enter) | `Hello, stranger!` |`Hello, stranger!`|
| hello.py | (only spaces) | `Hello, stranger!` |`Hello, stranger!`|

### `gate.py`
| Program | Input | Expected | Got |
|---|---|---|---|
| gate.py | GATE_PASSWORD = `example-only-1`, username = `Admin`, password = `example-only-1` |`access denied`|`access denied`|
| gate.py | GATE_PASSWORD = `example-only-1`, username = `admin`, password = `example-only-1 ` (with one space after it) |`access denied`|`access denied`|
| gate.py | GATE_PASSWORD = `example-only-1`, username = `admin`, password = `not-a-real-password` |`access denied`|`access denied`|
| gate.py | GATE_PASSWORD not set, username = `admin`, password (just press Enter) |`gate is not configured`|`gate is not configured`|
| gate.py | GATE_PASSWORD set to nothing, username = `admin`, password (just press Enter)  |`gate is not configured`|`gate is not configured`|
| gate.py | GATE_PASSWORD = `example-only-1`, username (just press Enter), password (just press Enter)  |`access denied`|`access denied`|


## Step 6. Right Way
| Program | Input | Expected | Got |
|---|---|---|---|
| gate.py | GATE_PASSWORD = `example-only-1`, username = `admin`, password = `example-only-1` |`access granted`|`access granted`|
| gate.py | GATE_PASSWORD = `example-only-1`, username = `admin`, password = `hello` |`access denied`|`access denied`|
| gate.py | GATE_PASSWORD = `example-only-1`, username = `Admin`, password = `example-only-1` |`access denied`|`access denied`|
| gate.py | GATE_PASSWORD = `example-only-1`, username = `admin`, password = `example-only-1 ` (with one space after it) |`access denied`|`access denied`|
| gate.py | GATE_PASSWORD = `example-only-1`, username = `admin`, password = `not-a-real-password` |`access denied`|`access denied`|
| gate.py | GATE_PASSWORD not set (use python gate.py), username = `admin`, password (just press Enter) |`gate is not configured`|`gate is not configured`|
| gate.py | GATE_PASSWORD set to nothing (use GATE_PASSWORD=), username = `admin`, password (just press Enter)  |`gate is not configured`|`gate is not configured`|
| gate.py | GATE_PASSWORD set to nothing (use GATE_PASSWORD=), username = `admin`, password = `example-only-1` |`gate is not configured`|`gate is not configured`|
| gate.py | GATE_PASSWORD = `example-only-1`, username (just press Enter), password (just press Enter)  |`access denied`|`access denied`|
| gate.py (without the rule) | GATE_PASSWORD not set (use python gate.py), username = `admin`, password (just press Enter) | `gate is not configured` | `access granted` |


## Section 4. Find the insecure thing
### `admin.py`
| Program | Input | Expected | Got |
|---|---|---|---|
| admin.py | password = `letmein` | `Password accepted.` and `Welcome to the admin panel.` | `Password accepted.` and `Welcome to the admin panel.` |
| admin.py | password = `hello` | no `Password accepted.` and no `Welcome to the admin panel.` | `Welcome to the admin panel.` |
| admin.py | password (just press enter) | no `Password accepted.` and no `Welcome to the admin panel.` | `Welcome to the admin panel.` |
| admin.py | password (spaces only) | no `Password accepted.` and no `Welcome to the admin panel.` | `Welcome to the admin panel.` |