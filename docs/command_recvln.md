# recvln

## Command name

- `recvln`

## Syntax

```text
recvln
```

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'recvln'
```

## Description of this command

- Waits until a line break (LF) is received.
- `result` is set to 1 when a line has been received. `result` is set to 0 if a timeout occurs, if there is no connection, or if the other side closes the connection. Data received before the disconnection is still checked.
- The timeout is the sum of the system variables `timeout` (seconds) and `mtimeout` (milliseconds). It restarts each time data is received. If both are 0 or not set, the command waits forever.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
recvln
```

## Remarks

- Unlike Tera Term, the received line is NOT set in `inputstr`.
- In version 1.34 and earlier, this command waited until the timeout even if the other side had closed the connection.

## Example

```text
; Requires an SSH server.
timeout = 5
connect 'localhost:2200 /ssh /user=foo /passwd=bar'
recvln
if result = 0 then
    messagebox 'timeout' 'recvln'
endif
```

## See also

- [wait](./command_wait.md)
- [waitln](./command_waitln.md)
- [TTL command reference](./command.md)
