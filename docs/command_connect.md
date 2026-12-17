# connect

## Command name

- `connect`

## Syntax

```text
connect <command line parameters>
```

| Parameter | Description |
| --- | --- |
| `command line parameters` | One string. Parameters are separated by spaces or tabs. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'connect' strExpression
```

## Description of this command

- Connects to a server, a serial port or a local shell.
- `result` is set to one of the following values.

    | result | Meaning |
    | --- | --- |
    | 2 | Connected |
    | 0 | Failed. The reason is set in the system variable `error`. |

- The following parameters can be used.

    | Parameter | Meaning |
    | --- | --- |
    | `host` or `host:port` | Server to connect to. The default port is 22 for SSH and 23 for telnet. |
    | `/ssh`, `/2` | Connect with SSH2. This is the default. |
    | `/user=` | User name (SSH) |
    | `/passwd=` | Password (SSH) |
    | `/keyfile=` | Private key file (SSH) |
    | `/auth=password`, `/auth=publickey`, `/auth=challenge` | Accepted but ignored |
    | `/nossh` | Connect with telnet |
    | `/T=0`, `/T=1` | Do not / do negotiate telnet options. The default is `/T=0`. |
    | `/C=` | Serial port |
    | `/cmd` | Start a local shell |

- If `/1`, `/ask4passwd` or an unknown parameter is given, `result` is set to 0 and no connection is made.

### Differences between Windows and WSL

- `/cmd` starts `cmd` on Windows. On WSL, it starts the shell in the environment variable `SHELL`, or `/bin/sh` if `SHELL` is not set.
- For `/C=` on Windows, specify `COM4` or just `4`. On WSL, specify a device file such as `/dev/ttyS4` or `/dev/pts/8`.
- The path of `/keyfile=` is converted as follows. On Windows, the path is used with `\` separators. On WSL, `\` is converted to `/`, and a path with a drive letter such as `c:\work` is converted to `/mnt/c/work`.

## Input examples

```text
connect 'myserver:22 /ssh /user=foo /passwd=bar'
connect 'myserver /ssh /user=foo /keyfile=id_rsa'
connect 'myserver:23 /nossh /T=1'
connect '/C=COM4'  ; Windows
connect '/C=/dev/ttyS4'  ; WSL
connect '/cmd'
```

## Remarks

- SSH host keys are accepted without verification. Use it only on a network you trust.
- Spaces cannot be used in a password or a file name, because parameters are separated by spaces.
- If an SSH connection already exists, `result` is set to 0 and the existing connection is kept. Other kinds of connection are closed and replaced.
- There is no parameter for a connection timeout.
- With `/T=1`, CR+LF sent by the server is converted to CR. Therefore, `recvln` and `waitln` do not match.

## Example

```text
; Requires an SSH server.
timeout = 5
connect 'localhost:2200 /ssh /user=foo /passwd=bar'
if result <> 2 then
    messagebox error 'connection failed'
    end
endif
wait '$'
sendln 'ls'
wait '$'
closett
```

## See also

- [disconnect](./command_disconnect.md)
- [testlink](./command_testlink.md)
- [wait](./command_wait.md)
- [sendln](./command_sendln.md)
- [setspeed](./command_setspeed.md)
- [setflowctrl](./command_setflowctrl.md)
- [gethostname](./command_gethostname.md)
- [TTL command reference](./command.md)
