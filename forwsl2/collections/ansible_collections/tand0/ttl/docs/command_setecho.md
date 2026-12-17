# setecho

## Command name

- `setecho`

## Syntax

```text
setecho <flag>
```

| Parameter | Description |
| --- | --- |
| `flag` | Only 0 can be used. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'setecho' p11Expression
```

## Description of this command

- `setecho 0` does nothing, because local echo is always off.
- If `flag` is not 0, an error occurs and the macro stops.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
setecho 0
```

## Remarks

- None.

## Example

```text
result = 5
setecho 0  ; => result = 5
```

## See also

- [send](./command_send.md)
- [dispstr](./command_dispstr.md)
- [TTL command reference](./command.md)
