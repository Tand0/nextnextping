# strsplit

## Command name

- `strsplit`

## Syntax

```text
strsplit <strvar> <separator> [<count>]
```

| Parameter | Description |
| --- | --- |
| `strvar` | String variable to split. Its value is not changed. |
| `separator` | Separator. |
| `count` | Maximum number of parts. The default is 10. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'strsplit' keyword strExpression p11Expression?
```

## Description of this command

- Splits a string and sets the parts in `groupmatchstr1`, `groupmatchstr2`, ...
- `result` is set to the number of parts.
- The last variable contains the rest of the string that was not split.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
strsplit s ','
strsplit s ',' 3
```

## Remarks

- The separator is used as it is. `\t` is not converted to a tab. Use `#9`.
- The first parameter must be a variable, not a string literal.
- `groupmatchstr1` to `groupmatchstr9` are cleared first. `groupmatchstr10` is set only when there are 10 or more parts.

## Example

```text
s = 'a,b,c,d'
strsplit s ','  ; => result = 4, groupmatchstr1 = 'a', groupmatchstr4 = 'd'
strsplit s ',' 2  ; => result = 2, groupmatchstr2 = 'b,c,d'
```

## See also

- [strjoin](./command_strjoin.md)
- [strmatch](./command_strmatch.md)
- [TTL command reference](./command.md)
