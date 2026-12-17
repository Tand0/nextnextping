# sendbreak

## Command name

- `sendbreak`

## Syntax

```text
sendbreak
```

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'sendbreak'
```

## Description of this command

- Sends `Ctrl-C` (0x03) to the server.
- Data that has been received but not yet read by `wait` is discarded before sending. It is still displayed and logged.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
sendbreak
```

## Remarks

- Unlike Tera Term, a break signal is not sent, even on a serial connection.
- If there is no connection, or if the other side has closed the connection, nothing is sent and no error occurs. Use `testlink` to check the connection.
- In version 1.33 and earlier, this command could wait forever if the other side had closed the connection.

## Example

```text
; Requires an SSH server.
timeout = 5
connect 'localhost:2200 /ssh /user=foo /passwd=bar'
wait '$'
sendln 'ping localhost'
pause 3
sendbreak
wait '$'
```

## See also

- [send](./command_send.md)
- [sendln](./command_sendln.md)
- [TTL command reference](./command.md)
