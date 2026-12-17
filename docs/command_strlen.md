# strlen

## Command name

- `strlen`

## Syntax

```text
strlen <string>
```

| Parameter | Description |
| --- | --- |
| `string` | String to measure. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'strlen' strExpression
```

## Description of this command

- Sets the length of a string in `result`.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
strlen 'abc'
```

## Remarks

- The length is the number of characters, not bytes. One Japanese character is counted as 1.

## Example

```text
strlen 'abc'  ; => result = 3
strlen ''  ; => result = 0
```

## See also

- [strcopy](./command_strcopy.md)
- [strscan](./command_strscan.md)
- [TTL command reference](./command.md)
