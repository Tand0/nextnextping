# wait4all

## Command name

- `wait4all`

## Syntax

```text
wait4all <string1> [<string2> ...]
```

| Parameter | Description |
| --- | --- |
| `string` | String to wait for. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'wait4all' strExpression+
```

## Description of this command

- Does the same thing as `wait`. It waits for data from the current connection only.
- Waits until one of the strings is received.
- `result` is set to the number of the string that was found (1 for the first parameter). If more than one is found, the one that appears first in the received data is used.
- `result` is set to 0 if a timeout occurs, if there is no connection, or if the other side closes the connection. Data received before the disconnection is still checked.
- The timeout is the sum of the system variables `timeout` (seconds) and `mtimeout` (milliseconds). It restarts each time data is received. If both are 0 or not set, the command waits forever.
- Data up to the string that was found is discarded. Data after it is kept for the next command.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
wait4all '$'
wait4all 'login:' 'password:'
```

## Remarks

- In version 1.34 and earlier, this command waited until the timeout even if the other side had closed the connection.
- Escape sequences such as colors are removed before comparison.
- Unlike Tera Term, data from other windows is not checked.

## Example

```text
; Requires an SSH server.
timeout = 5
connect 'localhost:2200 /ssh /user=foo /passwd=bar'
wait4all '$' '#'
if result = 0 then
    messagebox 'timeout' 'wait'
elseif result = 1 then
    sendln 'ls'
endif
```

## See also

- [wait](./command_wait.md)
- [waitln](./command_waitln.md)
- [recvln](./command_recvln.md)
- [flushrecv](./command_flushrecv.md)
- [TTL command reference](./command.md)
