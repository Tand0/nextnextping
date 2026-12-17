# strcompare

## Command name

- `strcompare`

## Syntax

```text
strcompare <string1> <string2>
```

| Parameter | Description |
| --- | --- |
| `string1` | String to compare. |
| `string2` | String to compare. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'strcompare' strExpression strExpression
```

## Description of this command

- Compares two strings and sets `result`.

    | result | Meaning |
    | --- | --- |
    | -1 | string1 < string2 |
    | 0 | string1 = string2 |
    | 1 | string1 > string2 |

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
strcompare s 'abc'
```

## Remarks

- Uppercase and lowercase letters are distinguished. The order is the order of Unicode code points.

## Example

```text
strcompare 'abc' 'abc'  ; => result = 0
strcompare 'abc' 'abd'  ; => result = -1
strcompare 'b' 'a'  ; => result = 1
```

## See also

- [strscan](./command_strscan.md)
- [strmatch](./command_strmatch.md)
- [TTL command reference](./command.md)
