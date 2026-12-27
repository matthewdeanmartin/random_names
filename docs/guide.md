# User guide

## Convert an integer to a name

```python
from random_names.make_name import number_to_name

name = number_to_name(100, "prefix", "q")
assert name == "prefix_q_activated"
```

`number_to_name(value, prefix, post_type)` uses a bundled 10,000-word list.
The output starts with the supplied prefix and post type, followed by one or
more words. Given the same integer and arguments, it returns the same name.

## Recover the integer

```python
from random_names.make_name import number_from_name

assert number_from_name("prefix_q_activated") == 100
```

The parser recognizes `_q_` and `_a_` between the prefix and generated words.
Use one of those markers if you need the reverse conversion. Names generated
with different word lists may not decode to the same value, so keep the
package's word list consistent wherever you exchange names.

## Use words in another language

Pass the same ordered list to both functions. For example, these Japanese words
let you name a post without changing the default English vocabulary.

```python
from random_names.make_name import number_from_name, number_to_name

words = ("空", "海", "森", "月")
name = number_to_name(9, "記事", "a", words=words)
assert name == "記事_a_海_森"
assert number_from_name(name, words=words) == 9
```

Supply at least two distinct, nonempty words without underscores. Shorter lists
produce longer names. Keep the spelling and order stable and avoid `_q_` or
`_a_` in the prefix. The name does not store which word list you used.

The name is an identifier aid, not a secret or a cryptographic token. The
mapping is reversible by design.
