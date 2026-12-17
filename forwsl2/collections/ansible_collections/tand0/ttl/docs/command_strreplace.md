# strreplace

## Command name

- `strreplace`

## Syntax

```text
strreplace <strvar> <pos> <regular expression> <new string>
```

| Parameter | Description |
| --- | --- |
| `strvar` | String variable to change. |
| `pos` | Position to start searching from. The first character is 1. |
| `regular expression` | Pattern to search for. |
| `new string` | String to replace with. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'strreplace' keyword p11Expression strExpression strExpression
```

## Description of this command

- Replaces the first part that matches the regular expression. Only one part is replaced.
- `result` is set to one of the following values.

    | result | Meaning |
    | --- | --- |
    | 1 | Replaced |
    | 0 | No match, or `pos` is out of range |
    | -1 | The regular expression is invalid |

- When a part is replaced, the matched string is set in `matchstr`, and the groups are set in `groupmatchstr1` to `groupmatchstr9`.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
strreplace s 1 '\.txt' '.doc'
```

## Remarks

- The syntax is that of the Python `re` module. To search for `.` itself, write `\.`.
- `new string` is used as it is. `\1` and `\n` are not converted.
- When you replace all parts in a loop, make sure that the new string does not match the pattern. Otherwise the loop never ends.
- Version 1.32 and earlier replaced all parts. This was changed in version 1.33 to match Tera Term.

## Example

```text
s = '192.168.1.10'
strreplace s 1 '\.' '_'  ; => result = 1, s = '192_168.1.10'
; To replace all parts, repeat until result becomes 0.
result = 1
while result <> 0
    strreplace s 1 '\.' '_'
endwhile
t = s  ; => t = '192_168_1_10'
```

## See also

- [strmatch](./command_strmatch.md)
- [strscan](./command_strscan.md)
- [strremove](./command_strremove.md)
- [TTL command reference](./command.md)
