# strmatch

## Command name

- `strmatch`

## Syntax

```text
strmatch <string> <regular expression>
```

| Parameter | Description |
| --- | --- |
| `string` | String to search. |
| `regular expression` | Pattern. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'strmatch' strExpression strExpression
```

## Description of this command

- Searches a string with a regular expression.
- `result` is set to the position of the match (the first character is 1), or 0 if there is no match.
- The strings that match the groups `(...)` are set in `groupmatchstr1`, `groupmatchstr2`, ...

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
strmatch s 'ver ([0-9]+)'
```

## Remarks

- The syntax is that of the Python `re` module.
- `matchstr` is not set. Use a group instead.
- Variables of groups that do not exist in the pattern keep their previous values.
- If the pattern is invalid, an error occurs and the macro stops.

## Example

```text
strmatch 'router01 up' '([a-z]+)([0-9]+)'  ; => result = 1, groupmatchstr1 = 'router', groupmatchstr2 = '01'
strmatch 'abc' 'z'  ; => result = 0
```

## See also

- [strreplace](./command_strreplace.md)
- [strscan](./command_strscan.md)
- [strsplit](./command_strsplit.md)
- [TTL command reference](./command.md)
