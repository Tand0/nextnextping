# scprecv

## Command name

- `scprecv`

## Syntax

```text
scprecv <remote file> [<local file>]
```

| Parameter | Description |
| --- | --- |
| `remote file` | File to receive. |
| `local file` | File name on the PC that runs the macro. If it is omitted, the same name is used. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'scprecv' strExpression strExpression?
```

## Description of this command

- Receives a file from the server through the current SSH connection. SFTP is used instead of SCP.
- The command returns after the transfer is complete.
- If there is no SSH connection, nothing happens. `result` is not changed in any case.

### Differences between Windows and WSL

- The path of the PC side is NOT converted on WSL. Use a Linux path such as `/mnt/c/work/data.txt`.

## Input examples

```text
scprecv 'data.txt'
scprecv '/tmp/data.txt' 'data.txt'
```

## Remarks

- If the transfer fails, an error occurs and the macro stops.
- The SFTP subsystem must be enabled on the server.

## Example

```text
; Requires an SSH server.
timeout = 5
connect 'localhost:2200 /ssh /user=foo /passwd=bar'
scprecv '/tmp/data.txt' 'data.txt'
filesearch 'data.txt'
closett
```

## See also

- [scpsend](./command_scpsend.md)
- [connect](./command_connect.md)
- [TTL command reference](./command.md)
