# send

## Command name

- `send`

## Syntax

```text
send <string> [<string> ...]
```

| Parameter | Description |
| --- | --- |
| `string` | String to send. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'send' strExpression+
```

## Description of this command

- Sends strings to the server in order. No line break is added.
- Data that has been received but not yet read by `wait` is discarded before sending. It is still displayed and logged.
- `result` is not changed.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
send 'password'#10
send 'abc' 'def'
```

## Remarks

- If there is no connection, nothing is sent and no error occurs.
- If the other side has already closed the connection, this command may wait forever. Check the connection with `testlink` before sending.
- Only strings can be sent. If an integer is given, the macro stops with an error. Use `#65` or `code2str` to send a character code.
- Strings are sent in UTF-8.

## Example

```text
; Requires an SSH server.
timeout = 5
connect 'localhost:2200 /ssh /user=foo /passwd=bar'
wait '$'
send 'ls' #10
wait '$'
```

## See also

- [sendln](./command_sendln.md)
- [sendtext](./command_sendtext.md)
- [sendbinary](./command_sendbinary.md)
- [wait](./command_wait.md)
- [TTL command reference](./command.md)
