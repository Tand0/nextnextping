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
- If there is no connection, or if the other side has closed the connection, nothing is sent and no error occurs. Use `testlink` to check the connection.
- In version 1.33 and earlier, this command could wait forever if the other side had closed the connection.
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
