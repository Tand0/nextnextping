# strscan

## Command name

- `strscan`

## Syntax

```text
strscan <string> <substring>
```

| Parameter | Description |
| --- | --- |
| `string` | String to search. |
| `substring` | String to look for. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'strscan' strExpression strExpression
```

## Description of this command

- Looks for a substring.
- `result` is set to its position (the first character is 1), or 0 if it is not found.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
strscan s 'error'
```

## Remarks

- Uppercase and lowercase letters are distinguished.

## Example

```text
strscan 'tera term' 'term'  ; => result = 6
strscan 'tera term' 'x'  ; => result = 0
```

## See also

- [strmatch](./command_strmatch.md)
- [strcopy](./command_strcopy.md)
- [TTL command reference](./command.md)
