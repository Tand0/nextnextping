# pause

## Command name

- `pause`

## Syntax

```text
pause <seconds>
```

| Parameter | Description |
| --- | --- |
| `seconds` | Time to wait. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'pause' p11Expression
```

## Description of this command

- Pauses the macro for the specified time in seconds. `result` is not changed.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
pause 10
```

## Remarks

- Data received during the pause is processed by the next command that receives data.

## Example

```text
result = 5
pause 1  ; => result = 5
```

## See also

- [mpause](./command_mpause.md)
- [wait](./command_wait.md)
- [TTL command reference](./command.md)
