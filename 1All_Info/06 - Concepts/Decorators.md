---
title: "decorators (functools.wraps)"
aliases:
  - "decorators (functools.wraps)"
  - "Decorators"
type: "concept"
kind: "Python language"
used-in-files: 1
tags:
  - "voice-pc-assistant"
  - "concept"
---
# decorators (functools.wraps)

> A *decorator* is a function that takes another function and returns a new one that does extra work around it.

*Python language* · used by **1** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
A *decorator* is a function that takes another function and returns a new one that does extra work around it. Writing `@logged` above a function means: replace `add` with `logged(add)`. In `action_log.py`, `@logged` writes every call of a function, its arguments and its result (or error) into the log, then returns the result as normal.

`functools.wraps(function)` copies the original name and docstring onto the wrapper, so tools and tracebacks still show the real function name.

The wrapper catches an error only to log it, then **re-raises** it: logging never hides a failure.

## A small example
```python
import functools

def shout(function):
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        print("calling", function.__name__)
        return function(*args, **kwargs)
    return wrapper

@shout
def add(a, b):
    return a + b

print(add(2, 3))     # prints "calling add", then 5
```

## Common mistakes and limits
- A decorator that swallows errors would hide bugs; this one re-raises.

## How this project uses it
| File | How it uses it |
|---|---|
| [[control/action_log\|action_log.py]] | `logged(function)` returns a `wrapper` (decorated with `@functools.wraps(function)`) that calls the function inside `try`, logs the call with its arguments and result, and logs and re-raises any error. |

## Related concepts
[[06 - Concepts/try except finally|try / except / finally]] · [[06 - Concepts/json|json]] · [[06 - Concepts/threading|threading]]

## Where to learn more
Python documentation: `functools.wraps`. (Search for that name; the official documentation is the reference.)
