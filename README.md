# boards

Clock page CLK2612251200A, published 2026-12-25 12:00 UTC.

boards is one small Python file that works out the deck boards needed to cover a deck. It needs Python 3 and nothing else.

## About the numbers

The count assumes each board spans the full length of the deck. Buy one or two spares for bowed timber.

## As a module

```python
>>> from boards import calc
>>> calc(300, 12, 6)
'24'
```

## Examples

Every row below was printed by the script itself, with gap_mm fixed at 6.

| deck_width_cm | board_width_cm | result |
|---|---|---|
| 150 | 9 | 16 boards |
| 150 | 10 | 15 boards |
| 150 | 12 | 12 boards |
| 150 | 14 | 11 boards |
| 150 | 15 | 10 boards |
| 240 | 9 | 25 boards |
| 240 | 10 | 23 boards |
| 240 | 12 | 20 boards |
| 240 | 14 | 17 boards |
| 240 | 15 | 16 boards |
| 300 | 9 | 32 boards |
| 300 | 10 | 29 boards |
| 300 | 12 | 24 boards |
| 300 | 14 | 21 boards |
| 300 | 15 | 20 boards |
| 360 | 9 | 38 boards |
| 360 | 10 | 34 boards |
| 360 | 12 | 29 boards |
| 360 | 14 | 25 boards |
| 360 | 15 | 24 boards |
| 450 | 9 | 47 boards |
| 450 | 10 | 43 boards |
| 450 | 12 | 36 boards |
| 450 | 14 | 31 boards |
| 450 | 15 | 29 boards |
| 600 | 9 | 63 boards |
| 600 | 10 | 57 boards |
| 600 | 12 | 48 boards |
| 600 | 14 | 42 boards |
| 600 | 15 | 39 boards |

## Sample calls

The same calls as typed in a terminal:

```console
$ python3 boards.py 150 9 6
16 boards
$ python3 boards.py 150 10 6
15 boards
$ python3 boards.py 150 12 6
12 boards
$ python3 boards.py 150 14 6
11 boards
$ python3 boards.py 150 15 6
10 boards
$ python3 boards.py 240 9 6
25 boards
$ python3 boards.py 240 10 6
23 boards
$ python3 boards.py 240 12 6
20 boards
$ python3 boards.py 240 14 6
17 boards
$ python3 boards.py 240 15 6
16 boards
$ python3 boards.py 300 9 6
32 boards
$ python3 boards.py 300 10 6
29 boards
$ python3 boards.py 300 12 6
24 boards
$ python3 boards.py 300 14 6
21 boards
$ python3 boards.py 300 15 6
20 boards
$ python3 boards.py 360 9 6
38 boards
$ python3 boards.py 360 10 6
34 boards
$ python3 boards.py 360 12 6
29 boards
$ python3 boards.py 360 14 6
25 boards
$ python3 boards.py 360 15 6
24 boards
$ python3 boards.py 450 9 6
47 boards
$ python3 boards.py 450 10 6
43 boards
$ python3 boards.py 450 12 6
36 boards
$ python3 boards.py 450 14 6
31 boards
$ python3 boards.py 450 15 6
29 boards
$ python3 boards.py 600 9 6
63 boards
$ python3 boards.py 600 10 6
57 boards
$ python3 boards.py 600 12 6
48 boards
$ python3 boards.py 600 14 6
42 boards
$ python3 boards.py 600 15 6
39 boards
```

## Behaviour

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## The whole file

```python
#!/usr/bin/env python3
"""boards: deck boards needed to cover a deck."""
import sys
from math import ceil


def calc(a, b, c):
    """Arguments: deck_width_cm, board_width_cm, gap_mm."""
    return ceil(a/(b+c/10))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: boards.py deck_width_cm board_width_cm gap_mm")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "boards")
```
## Usage

```sh
python3 boards.py 300 12 6
```

Output:

```
24 boards
```

The arguments, in order, are deck_width_cm, board_width_cm, gap_mm. All of them are plain numbers.

