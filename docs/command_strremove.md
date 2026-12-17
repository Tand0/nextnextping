# strremove

## Command name

- `strremove`

## Syntax

```text
strremove <strvar> <pos> <len>
```

| Parameter | Description |
| --- | --- |
| `strvar` | String variable to change. |
| `pos` | Start position. The first character is 1. |
| `len` | Number of characters to remove. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'strremove' keyword p11Expression p11Expression
```

## Description of this command

- Removes characters from a string.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
strremove s 1 3
```

## Remarks

- Use 1 or more for `pos`. If it is 0 or less, the result is not correct.
- If the variable does not exist, an error occurs and the macro stops.

## Example

```text
s = 'abcdef'
strremove s 2 3  ; => s = 'aef'
```

## See also

- [strinsert](./command_strinsert.md)
- [strreplace](./command_strreplace.md)
- [strcopy](./command_strcopy.md)
- [TTL command reference](./command.md)
