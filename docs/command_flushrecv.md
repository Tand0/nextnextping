# flushrecv

## Command name

- `flushrecv`

## Syntax

```text
flushrecv
```

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'flushrecv'
```

## Description of this command

- Discards the received data that has not been read by `wait` or similar commands.
- Data that has already arrived is also read and discarded. It is still displayed and logged.
- `result` is not changed.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
flushrecv
```

## Remarks

- `send`, `sendln` and similar commands do the same thing internally before sending.

## Example

```text
; Requires an SSH server.
timeout = 5
connect 'localhost:2200 /ssh /user=foo /passwd=bar'
wait '$'
flushrecv
sendln 'ls'
wait '$'
```

## See also

- [wait](./command_wait.md)
- [send](./command_send.md)
- [sendln](./command_sendln.md)
- [TTL command reference](./command.md)
