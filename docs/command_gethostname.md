# gethostname

## Command name

- `gethostname`

## Syntax

```text
gethostname <strvar>
```

| Parameter | Description |
| --- | --- |
| `strvar` | String variable that receives the name. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'gethostname' keyword
```

## Description of this command

- During an SSH connection, sets the IP address of the server in `strvar`.
- In all other cases (telnet, serial, `/cmd` or no connection), sets the host name of the PC that runs the macro.

### Differences between Windows and WSL

- Without an SSH connection, the Windows computer name is returned on Windows, and the host name of WSL is returned on WSL.

## Input examples

```text
gethostname host
```

## Remarks

- None.

## Example

```text
gethostname host
strlen host
flag = (result > 0)  ; => flag = 1
```

## See also

- [connect](./command_connect.md)
- [getipv4addr](./command_getipv4addr.md)
- [TTL command reference](./command.md)
