# Password Strength Checker

A small Python script that rates how strong a password is and tells you
exactly what to change to make it stronger. The password is read with
hidden input and is **never printed, logged, or saved** anywhere.

## How it works

### 1. Rule checks (each worth points toward a 6-point total)

| Rule | Passes when... | Points |
|---|---|---|
| Length | 12 or more characters | 2 |
| Lowercase | contains at least one `a-z` | 1 |
| Uppercase | contains at least one `A-Z` | 1 |
| Digit | contains at least one `0-9` | 1 |
| Special character | contains one of `! @ # $ % ^ & * ( ) - _ = + [ ] { } ; : ' " , . < > / ? \ \| \` ~` | 1 |

### 2. Penalties (checked after the rules above)

- **Common password list** — if the password (case-insensitive) matches a
  short list of very common / frequently breached passwords (`password`,
  `123456`, `qwerty`, `password123`, `letmein`, `admin`, ...), the score is
  forced to **0** regardless of anything else. A common password is never
  "Strong," even if it happens to be long.
- **Long repeated runs** — if the same character repeats 4 or more times in
  a row (e.g. `aaaa`, `1111`), **2 points are subtracted** from the score.

### 3. Rating

| Score | Rating |
|---|---|
| 5 – 6 | **Strong** |
| 3 – 4 | **Medium** |
| 0 – 2 | **Weak** |

### 4. Advice

For every rule the password fails, the script prints a specific line of
advice naming exactly what's missing (e.g. "Add at least one uppercase
letter (A-Z)"), plus a note if the password is a known common password or
has a long repeated run.

## Privacy — how the password is kept safe

- The password is read using Python's [`getpass`](https://docs.python.org/3/library/getpass.html) module, so it is **not echoed to the screen**.
- The script **never prints the password**, **never writes it to a file**, and **never logs it** anywhere. Only the score, rating, and advice are shown.
- The password is held in a local variable only for the duration of the check and goes out of scope immediately after.

## How to run

Requires Python 3 (no external packages needed).

```bash
python3 password_checker.py
```

You'll be prompted:

```
Enter a password to check (input hidden):
```

Type your password (it won't appear on screen) and press Enter. You'll get
output like:

```
Strength: Strong  (score 6/6)
Advice:
  - Looks good — no changes needed.
```

## Test results

These are hardcoded dummy example passwords (not real credentials) run
through the scoring logic directly — see `generate_test_table.py` — purely
to demonstrate and verify the scoring rules. The interactive script itself
never uses hardcoded passwords; it always reads a real password via
`getpass`.

| Password | Rating | Score | Advice |
|---|---|---|---|
| `password123` | Weak | 0/6 | This is one of the most common/breached passwords in the world — never use it, no matter how it otherwise scores.; Make it at least 12 characters long (currently 11).; Add at least one uppercase letter (A-Z).; Add at least one special character (e.g. ! @ # $ % ^ & *). |
| `123456` | Weak | 0/6 | This is one of the most common/breached passwords in the world — never use it, no matter how it otherwise scores.; Make it at least 12 characters long (currently 6).; Add at least one lowercase letter (a-z).; Add at least one uppercase letter (A-Z).; Add at least one special character (e.g. ! @ # $ % ^ & *). |
| `qwerty` | Weak | 0/6 | This is one of the most common/breached passwords in the world — never use it, no matter how it otherwise scores.; Make it at least 12 characters long (currently 6).; Add at least one uppercase letter (A-Z).; Add at least one digit (0-9).; Add at least one special character (e.g. ! @ # $ % ^ & *). |
| `Summer2024` | Medium | 3/6 | Make it at least 12 characters long (currently 10).; Add at least one special character (e.g. ! @ # $ % ^ & *). |
| `Gh7$kLp9!2mZ` | Strong | 6/6 | Looks good — no changes needed. |
| `Tr0ub4dor&3xtraSecure!` | Strong | 6/6 | Looks good — no changes needed. |
| `aaaaaaaaaaaa` | Weak | 1/6 | Add at least one uppercase letter (A-Z).; Add at least one digit (0-9).; Add at least one special character (e.g. ! @ # $ % ^ & *).; Avoid long runs of the same character (e.g. 'aaaa', '1111'). |
| `P@ssw0rd` | Medium | 4/6 | Make it at least 12 characters long (currently 8). |

### Confirmed checks

- ✅ `password123` → **Weak** (it's a known common/breached password, forced to 0 regardless of its character mix)
- ✅ A long, mixed-character password (`Gh7$kLp9!2mZ`, `Tr0ub4dor&3xtraSecure!`) → **Strong**
- ✅ Advice always names the exact rule(s) that failed
- ✅ The password is never printed to the console or written to any file — only `getpass()` is used for input, and only the score/advice are output

## Files

- `password_checker.py` — the main interactive tool
- `generate_test_table.py` — regenerates the test table above from hardcoded example strings (for documentation only)
