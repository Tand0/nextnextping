# waitn

## Command name

- `waitn`

## Syntax

```text
waitn <length>
```

| Parameter | Description |
| --- | --- |
| `length` | Number of bytes. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'waitn' p11Expression
```

## Description of this command

- **This command is not supported.** An error occurs and the macro stops.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
waitn 10
```

## Remarks

- The grammar accepts this command, so `pyttl --check` does not report it.

## Example

```text
; This command stops the macro with an error.
waitn 10
```

## See also

- [wait](./command_wait.md)
- [recvln](./command_recvln.md)
- [TTL command reference](./command.md)
