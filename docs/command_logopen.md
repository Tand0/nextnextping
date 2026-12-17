# logopen

## Command name

- `logopen`

## Syntax

```text
logopen <filename> <binary flag> <append flag> [<plain text flag> [<timestamp flag> [<hide dialog flag> [<include screen buffer flag> [<timestamp type>]]]]]
```

| Parameter | Description |
| --- | --- |
| `filename` | Log file. |
| `binary flag` | If it is not 0, timestamps are not added. |
| `append flag` | 0: overwrite the file. Other than 0: append to the file. |
| `plain text flag` | Ignored. |
| `timestamp flag` | If it is not 0, a timestamp is added to the beginning of each line. |
| `hide dialog flag` | Ignored. |
| `include screen buffer flag` | Ignored. |
| `timestamp type` | Format of the timestamp. The default is 0. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'logopen' strExpression p11Expression+
```

## Description of this command

- Starts logging. Received data and the output of `dispstr`, `assert` and similar commands are written to the file.
- If a log is already open, it is closed first.
- The following timestamps can be used.

    | timestamp type | Meaning | Example |
    | --- | --- | --- |
    | 0 | Local time | `[2026-12-17 20:04:13.370]` |
    | 1 | UTC | `[2026-12-17 11:04:31.948]` |
    | 2 | Elapsed time since logging started | `[0 00:00:01.125]` |
    | 3 | Elapsed time since the connection was made | `[0 00:00:03.235]` |

- `result` is not changed.

### Differences between Windows and WSL

- On Windows, the path is used with `\` separators. On WSL, `\` is converted to `/`, and a path with a drive letter such as `c:\work` is converted to `/mnt/c/work`.
- Line breaks in received data are written as CR+LF on Windows and as LF on WSL.

## Input examples

```text
logopen 'a.log' 0 0
logopen 'a.log' 0 1 0 1
logopen 'a.log' 0 0 0 1 0 0 2
```

## Remarks

- If the file cannot be opened, an error occurs and the macro stops.
- The file name cannot contain the format characters of the Tera Term log settings.
- The log is written in UTF-8. Escape sequences are removed.
- `append flag` cannot be omitted, although the grammar allows it. If it is omitted, the macro stops with an error.
- On WSL, write the drive letter in lowercase. `C:\work` is converted to `/mnt/C/work`, which normally does not exist.

## Example

```text
logopen 'sample.log' 0 0
logwrite 'first'#10
logclose
fileopen fh 'sample.log' 0
filereadln fh line  ; => line = 'first'
fileclose fh
filedelete 'sample.log'
```

## See also

- [logclose](./command_logclose.md)
- [logwrite](./command_logwrite.md)
- [logpause](./command_logpause.md)
- [logstart](./command_logstart.md)
- [changedir](./command_changedir.md)
- [TTL command reference](./command.md)
