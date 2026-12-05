# Exam Rank 3 — Python (42)

14 subjects · 6 levels · Python 3
Source: https://rank03.42exam.net/

To validate the exam you need **1 subject per level (6 total)**.
Each file below contains: assignment summary, signature, a **MEMORY hook**, an optimal
implementation, and all the site's examples as `assert` statements (run the file to self-check).

## ⚠️ Moulinette safety (regras de funções)

Pesquisa externa (o site só diz "allowed functions: none"): o guia
https://note.com/it_morning/n/n070a3e238fe6?hl=en recomenda **escrever tudo à mão** — sem
`sorted()`, `.sort()`, `set()`, `Counter`, etc. — porque a lista de funções proibidas
**varia conforme o problema, o campus e o ano**.

Por isso todas as soluções aqui usam apenas:

- laços (`for` / `while`), listas, dicionários e indexes;
- métodos simples de string (`lower`, `isalpha`, `isdigit`, `isspace`, `find`);
- builtins básicos (`len`, `range`, `ord`, `chr`, `divmod`).

**Sem `import`, sem `sorted`, sem `.sort()`, sem `set`, sem `Counter`.**
O `cryptic_sorter` usa insertion sort manual (estável); `anagram` e
`string_permutation_checker` contam com um dict `+1 / -1`; `hidenp` usa dois ponteiros.

> No dia da prova, **leia o enunciado na tela**: nomes de funções e condições mudam entre versões.

## Cheat sheet — one hook per subject

| Level | File | Function | Memory hook |
|:---:|---|---|---|
| 1 | `level1/py_bracket_validator.py` ⭐ | `bracket_validator` | Stack: push openers, pop & match closers → empty stack means valid |
| 1 | `level1/py_cryptic_sorter.py` | `cryptic_sorter` | Insertion sort on `(len, lower, #vowels)` — stable, no `sorted()`/`sort()` |
| 2 | `level2/py_echo_validator.py` | `echo_validator` | Letters only → lowercase → `s == s[::-1]` (empty ⇒ False) |
| 2 | `level2/py_mirror_matrix.py` ⭐ | `mirror_matrix` | `[row[::-1] for row in matrix]` |
| 3 | `level3/py_hidenp.py` ⭐ | `hidenp` | Two pointers: walk `big`, advance `small` on match |
| 3 | `level3/py_inter.py` | `inter` | Walk `s1`; keep `c` if `c in s2` and not seen yet |
| 3 | `level3/py_number_base_converter.py` | `number_base_converter` | `DIGITS` alphabet; parse `n = n*b + v`, emit with `divmod` |
| 3 | `level3/py_pattern_tracker.py` | `pattern_tracker` | Index loop and `ord(b) == ord(a) + 1` |
| 4 | `level4/py_anagram.py` ⭐ | `anagram` | One dict `+1 / -1`, lowercase, spaces dropped |
| 4 | `level4/py_shadow_merge.py` ⭐ | `shadow_merge` | Two pointers, append smaller, glue the leftovers |
| 4 | `level4/py_string_permutation_checker.py` | `string_permutation_checker` | Same `+1 / -1` dict, clean nothing |
| 5 | `level5/py_string_sculptor.py` | `string_sculptor` | Counter ticks **only on letters**: even → lower, odd → upper |
| 5 | `level5/py_twist_sequence.py` ⭐ | `twist_sequence` | `k %= len(a)` then `a[-k:] + a[:-k]` |
| 6 | `level6/py_whisper_cipher.py` ⭐ | `whisper_cipher` | Base `'a'`/`'A'`; `chr((ord(c)-base+shift) % 26 + base)` |

⭐ = shortest one to memorize per level (the 6 to validate).

## Universal patterns worth memorizing

- **Nesting / matching** → stack.
- **Subsequence** → one iterator + `all(c in it ...)`.
- **Anagram / permutation** → hand-written dict with `+1 / -1` (no `Counter`).
- **Two sorted inputs** → two pointers.
- **Rotation** → modulo + slice.
- **Caesar / alphabet math** → `ord - base`, `% 26`, `+ base`.
- **Forbidden `sorted()`** → insertion sort (it is automatically stable).

## Run all self-checks

```bash
python "level1/py_bracket_validator.py"
python "level1/py_cryptic_sorter.py"
# ... or, from this folder:
for f in level*/*.py; do python "$f" || break; done
```
