# unlink

## Command name

- `unlink`

## Syntax

```text
unlink
```

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'unlink'
```

## Description of this command

- Closes the current connection and discards received data that has not been read.
- `unlink`, `closett` and `disconnect` do the same thing in this application.
- The macro continues to run, and you can call `connect` again.
- `result` is not changed.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
unlink
```

## Remarks

- The connection is also closed automatically when the macro ends.

## Example

```text
; Nothing happens if there is no connection.
unlink
testlink  ; => result = 0
```

## See also

- [connect](./command_connect.md)
- [testlink](./command_testlink.md)
- [closett](./command_closett.md)
- [disconnect](./command_disconnect.md)
- [TTL command reference](./command.md)
