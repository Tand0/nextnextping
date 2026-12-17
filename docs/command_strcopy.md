# strcopy

## Command name

- `strcopy`

## Syntax

```text
strcopy <string> <pos> <len> <strvar>
```

| Parameter | Description |
| --- | --- |
| `string` | Source string. |
| `pos` | Start position. The first character is 1. |
| `len` | Number of characters. |
| `strvar` | String variable that receives the result. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'strcopy' strExpression p11Expression p11Expression keyword
```

## Description of this command

- Copies a part of a string to `strvar`.
- If `pos` is less than 1, it is treated as 1. If `pos` is beyond the end, an empty string is set.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
strcopy s 1 3 t
```

## Remarks

- Positions are counted in characters, not bytes.

## Example

```text
strcopy 'abcdef' 2 3 s  ; => s = 'bcd'
strcopy 'abc' 9 2 s  ; => s = ''
```

## See also

- [strscan](./command_strscan.md)
- [strlen](./command_strlen.md)
- [strremove](./command_strremove.md)
- [TTL command reference](./command.md)
