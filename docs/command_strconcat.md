# strconcat

## Command name

- `strconcat`

## Syntax

```text
strconcat <strvar> <string>
```

| Parameter | Description |
| --- | --- |
| `strvar` | String variable to append to. |
| `string` | String to append. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'strconcat' keyword strExpression
```

## Description of this command

- Appends a string to the end of `strvar`. `result` is not changed.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
strconcat path 'a.txt'
```

## Remarks

- If the variable does not exist, an error occurs and the macro stops.

## Example

```text
s = 'abc'
strconcat s 'def'  ; => s = 'abcdef'
```

## See also

- [strinsert](./command_strinsert.md)
- [sprintf2](./command_sprintf2.md)
- [strjoin](./command_strjoin.md)
- [TTL command reference](./command.md)
