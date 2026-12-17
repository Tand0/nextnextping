# loginfo

## Command name

- `loginfo`

## Syntax

```text
loginfo <strvar>
```

| Parameter | Description |
| --- | --- |
| `strvar` | String variable. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'loginfo' strExpression
```

## Description of this command

- **This command is not supported.** An error occurs and the macro stops.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
loginfo filename
```

## Remarks

- The grammar accepts this command, so `pyttl --check` does not report it.

## Example

```text
; This command stops the macro with an error.
filename = ''
loginfo filename
```

## See also

- [logopen](./command_logopen.md)
- [logclose](./command_logclose.md)
- [TTL command reference](./command.md)
