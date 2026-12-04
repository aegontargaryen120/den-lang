# Den

It's a simple stack-based language written in python!

Here's an example of how to print `Hello, world!` below:

``` console
$ touch test.den
$ echo '"Hello, world!" .' >> test.den
$ ./den.py test.den
Hello, world!
```

## Quick Start

``` console
$ ./den.py examples/print_string.den
Hello, world!
```

## Instructions

Typing in a string or a number (integer or floating-point) will push it onto an implicit "stack":

``` console
34.2
```

The `.` command prints the top of the stack:

``` console
34 .
```

The `+`, `-`, `*`, and `/` commands all do arithmetic:

``` console
34 35 + .
500 80 - .
5 20 * .
100 4 / .
```

The `pop` command pops the top of the stack:

``` console
"Hello, world!"
pop
.                    // Error
```

> [!NOTE]
> The `//` comment is educational, i.e. comments are not supported in the actual language.
