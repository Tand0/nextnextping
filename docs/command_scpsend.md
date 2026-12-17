# scpsend

## Command name

- `scpsend`

## Syntax

```text
scpsend <local file> [<remote file>]
```

| Parameter | Description |
| --- | --- |
| `local file` | File to send. |
| `remote file` | File name on the server. If it is omitted, the same name is used. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'scpsend' strExpression strExpression?
```

## Description of this command

- Sends a file to the server through the current SSH connection. SFTP is used instead of SCP.
- The command returns after the transfer is complete.
- If there is no SSH connection, nothing happens. `result` is not changed in any case.

### Differences between Windows and WSL

- The path of the PC side is NOT converted on WSL. Use a Linux path such as `/mnt/c/work/data.txt`.

## Input examples

```text
scpsend 'data.txt'
scpsend 'data.txt' '/tmp/data.txt'
```

## Remarks

- If the transfer fails, an error occurs and the macro stops.
- The SFTP subsystem must be enabled on the server.

## Example

```text
; Requires an SSH server.
timeout = 5
connect 'localhost:2200 /ssh /user=foo /passwd=bar'
scpsend 'data.txt' '/tmp/data.txt'
closett
```

## See also

- [scprecv](./command_scprecv.md)
- [connect](./command_connect.md)
- [TTL command reference](./command.md)
