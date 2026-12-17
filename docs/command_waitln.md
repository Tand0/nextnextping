# waitln

## Command name

- `waitln`

## Syntax

```text
waitln <string1> [<string2> ...]
```

| Parameter | Description |
| --- | --- |
| `string` | String to wait for. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'waitln' strExpression+
```

## Description of this command

- Waits until one of the strings followed by a line break (LF) is received. In other words, the string must be at the end of a line.
- `result` is set to the number of the string that was found (1 for the first parameter). `result` is set to 0 if a timeout occurs, if there is no connection, or if the other side closes the connection. Data received before the disconnection is still checked.
- The timeout is the sum of the system variables `timeout` (seconds) and `mtimeout` (milliseconds). It restarts each time data is received. If both are 0 or not set, the command waits forever.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
waitln 'done'
waitln 'OK' 'ERROR'
```

## Remarks

- If CR+LF is received as a line break, this command does not match, because CR is left between the string and LF. Use `wait` instead. With `connect '/cmd'`, line breaks are converted to LF on both systems, so this problem does not occur.
- Unlike Tera Term, the received line is NOT set in `inputstr`.
- In version 1.34 and earlier, this command waited until the timeout even if the other side had closed the connection.

## Example

```text
; Requires a local shell.
timeout = 10
connect '/cmd'
sendln 'echo done'
waitln 'done'
```

## See also

- [wait](./command_wait.md)
- [recvln](./command_recvln.md)
- [TTL command reference](./command.md)
