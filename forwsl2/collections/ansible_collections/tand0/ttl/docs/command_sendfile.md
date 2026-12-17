# sendfile

## Command name

- `sendfile`

## Syntax

```text
sendfile <filename> <binary flag>
```

| Parameter | Description |
| --- | --- |
| `filename` | File to send. |
| `binary flag` | Binary flag. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'sendfile' strExpression p11Expression
```

## Description of this command

- **This command is not supported.** An error occurs and the macro stops.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
sendfile 'data.txt' 0
```

## Remarks

- Use `scpsend` to send a file, or `fileread` and `send` to send its contents.
- The grammar accepts this command, so `pyttl --check` does not report it.

## Example

```text
; This command stops the macro with an error.
sendfile 'data.txt' 0
```

## See also

- [scpsend](./command_scpsend.md)
- [fileread](./command_fileread.md)
- [send](./command_send.md)
- [TTL command reference](./command.md)
