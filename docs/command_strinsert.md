# strinsert

## Command name

- `strinsert`

## Syntax

```text
strinsert <strvar> <pos> <string>
```

| Parameter | Description |
| --- | --- |
| `strvar` | String variable to change. |
| `pos` | Position to insert at. The first character is 1. |
| `string` | String to insert. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'strinsert' keyword p11Expression strExpression
```

## Description of this command

- Inserts a string before the character at `pos`.
- If `pos` is beyond the end, the string is appended.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
strinsert s 1 '#'
```

## Remarks

- Use 1 or more for `pos`. If it is 0 or less, the position is counted from the end.
- If the variable does not exist, an error occurs and the macro stops.

## Example

```text
s = 'abc'
strinsert s 2 'X'  ; => s = 'aXbc'
```

## See also

- [strremove](./command_strremove.md)
- [strconcat](./command_strconcat.md)
- [TTL command reference](./command.md)
