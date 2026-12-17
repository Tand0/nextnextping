# closett

## Command name

- `closett`

## Syntax

```text
closett
```

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'closett'
```

## Description of this command

- Closes the current connection and discards received data that has not been read.
- `closett`, `disconnect` and `unlink` do the same thing in this application.
- The macro continues to run, and you can call `connect` again.
- `result` is not changed.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
closett
```

## Remarks

- The connection is also closed automatically when the macro ends.
- Unlike Tera Term, the window of this application is not closed.

## Example

```text
; Nothing happens if there is no connection.
closett
testlink  ; => result = 0
```

## See also

- [connect](./command_connect.md)
- [testlink](./command_testlink.md)
- [disconnect](./command_disconnect.md)
- [unlink](./command_unlink.md)
- [TTL command reference](./command.md)
