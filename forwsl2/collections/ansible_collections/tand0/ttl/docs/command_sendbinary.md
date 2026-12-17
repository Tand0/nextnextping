# sendbinary

## Command name

- `sendbinary`

## Syntax

```text
sendbinary <data> [<data> ...]
```

| Parameter | Description |
| --- | --- |
| `data` | String to send. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'sendbinary' (strExpression|p11Expression)+
```

## Description of this command

- Does the same thing as `send`. The strings are sent in UTF-8 without a line break.
- Data that has been received but not yet read by `wait` is discarded before sending. It is still displayed and logged.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
sendbinary 'abc'
sendbinary #27'[A'
```

## Remarks

- The grammar accepts integers, but they cannot be sent. Only strings can be sent. If an integer is given, the macro stops with an error. Use `#65` or `code2str` to send a character code.
- If there is no connection, or if the other side has closed the connection, nothing is sent and no error occurs. Use `testlink` to check the connection.
- In version 1.33 and earlier, this command could wait forever if the other side had closed the connection.
- Bytes of 0x80 and above cannot be sent as they are, because they are converted to UTF-8.

## Example

```text
; Requires an SSH server.
timeout = 5
connect 'localhost:2200 /ssh /user=foo /passwd=bar'
wait '$'
sendbinary 'ls'#10
wait '$'
```

## See also

- [send](./command_send.md)
- [sendln](./command_sendln.md)
- [TTL command reference](./command.md)
