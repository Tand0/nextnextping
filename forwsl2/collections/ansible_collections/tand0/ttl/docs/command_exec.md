# exec

## Command name

- `exec`

## Syntax

```text
exec <command line> [<show> [<wait> [<base directory>]]]
```

| Parameter | Description |
| --- | --- |
| `command line` | Command to execute. |
| `show` | `'show'`, `'minimize'`, `'maximize'` or `'hide'`. |
| `wait` | 0: do not wait (default). Other than 0: wait until the command ends. |
| `base directory` | Folder in which the command runs. If it does not exist, the current folder is used. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'exec' strExpression (strExpression (p11Expression strExpression?) ? )?
```

## Description of this command

- Executes a command through the shell of the OS.
- If `wait` is not 0, `result` is set to the exit code of the command.
- If `wait` is 0, the macro continues immediately and `result` is not changed.

### Differences between Windows and WSL

- On Windows, the command is executed by `cmd.exe`. On WSL, it is executed by `/bin/sh`. Use the commands and the syntax of each shell.
- On WSL, `base directory` is NOT converted. Use a Linux path.
- If the command does not exist, `result` is 1 on Windows and 127 on WSL.

## Input examples

```text
exec 'notepad.exe'  ; Windows
exec 'ls > list.txt' 'hide' 1  ; WSL
exec 'make.bat' 'hide' 1 'c:\work'  ; Windows
```

## Remarks

- The value of `show` is checked, but the command is always started with a hidden window setting on Windows. On WSL, it has no effect.
- If `show` is another string, an error occurs and the macro stops.
- Do not include untrusted input in the command line, because it is interpreted by the shell.
- To use a UNC path such as `\\server\share` in a batch file on Windows, use `pushd` and `popd`.

## Example

```text
exec 'echo abc>sample.txt' 'hide' 1  ; => result = 0
exec 'exit 3' 'hide' 1  ; => result = 3
filedelete 'sample.txt'
```

## See also

- [connect](./command_connect.md)
- [getenv](./command_getenv.md)
- [setdir](./command_setdir.md)
- [TTL command reference](./command.md)
