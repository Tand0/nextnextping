# strtrim

## Command name

- `strtrim`

## Syntax

```text
strtrim <strvar> <characters>
```

| Parameter | Description |
| --- | --- |
| `strvar` | String variable to change. |
| `characters` | Characters to remove. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'strtrim' keyword strExpression
```

## Description of this command

- Removes the specified characters from both ends of a string.
- Escape sequences such as `\t` can be used in `characters`.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
strtrim s ' \t\r\n'
```

## Remarks

- Non-ASCII characters cannot be specified in `characters`.
- If the variable does not exist, an error occurs and the macro stops.

## Example

```text
s = '  abc  '
strtrim s ' '  ; => s = 'abc'
```

## See also

- [strspecial](./command_strspecial.md)
- [strreplace](./command_strreplace.md)
- [TTL command reference](./command.md)
