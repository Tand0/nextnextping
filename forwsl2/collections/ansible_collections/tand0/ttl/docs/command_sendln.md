# sendln

## Command name

- `sendln`

## Syntax

```text
sendln [<string> ...]
```

| Parameter | Description |
| --- | --- |
| `string` | String to send. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'sendln' strExpression*
```

## Description of this command

- Sends strings to the server. A line break (LF) is added to each string.
- If no string is given, only a line break is sent.
- Data that has been received but not yet read by `wait` is discarded before sending. It is still displayed and logged.
- `result` is not changed.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
sendln 'ls -l'
sendln
```

## Remarks

- `sendln 'a' 'b'` sends two lines, `a` and `b`. Join the strings with `strconcat` to send one line.
- LF (0x0A) is sent as the line break, not CR.
- If there is no connection, nothing is sent and no error occurs.
- If the other side has already closed the connection, this command may wait forever. Check the connection with `testlink` before sending.
- Only strings can be sent. If an integer is given, the macro stops with an error. Use `#65` or `code2str` to send a character code.

## Example

```text
; Requires an SSH server.
timeout = 5
connect 'localhost:2200 /ssh /user=foo /passwd=bar'
wait '$'
sendln 'ls -l'
wait '$'
```

## See also

- [send](./command_send.md)
- [wait](./command_wait.md)
- [TTL command reference](./command.md)
