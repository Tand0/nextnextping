# disconnect

## Command name

- `disconnect`

## Syntax

```text
disconnect
```

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'disconnect'
```

## Description of this command

- Closes the current connection and discards received data that has not been read.
- `disconnect`, `closett` and `unlink` do the same thing in this application.
- The macro continues to run, and you can call `connect` again.
- `result` is not changed.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
disconnect
```

## Remarks

- The connection is also closed automatically when the macro ends.
- Unlike Tera Term, no parameter can be given.

## Example

```text
; Nothing happens if there is no connection.
disconnect
testlink  ; => result = 0
```

## See also

- [connect](./command_connect.md)
- [testlink](./command_testlink.md)
- [closett](./command_closett.md)
- [unlink](./command_unlink.md)
- [TTL command reference](./command.md)
