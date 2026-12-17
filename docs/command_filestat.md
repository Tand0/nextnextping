# filestat

## Command name

- `filestat`

## Syntax

```text
filestat <filename> <size> [<mtime> [<drive>]]
```

| Parameter | Description |
| --- | --- |
| `filename` | File to check. |
| `size` | Integer variable that receives the size in bytes. |
| `mtime` | String variable that receives the time of the last update, such as `2026-12-17 20:04:13`. |
| `drive` | String variable that receives the drive letter. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'filestat' strExpression keyword (keyword keyword?)?
```

## Description of this command

- Gets the information of a file.
- `result` is set to 0 on success.
- If the file does not exist, `result` is set to -1 and the variables are not changed.

### Differences between Windows and WSL

- `drive` is a drive letter without a colon, such as `C`, on Windows. On WSL, it is always an empty string.
- On Windows, the path is used with `\` separators. On WSL, `\` is converted to `/`, and a path with a drive letter such as `c:\work` is converted to `/mnt/c/work`.

## Input examples

```text
filestat 'a.txt' size
filestat 'a.txt' size mtime drive
```

## Remarks

- The time is local time.
- On WSL, write the drive letter in lowercase. `C:\work` is converted to `/mnt/C/work`, which normally does not exist.

## Example

```text
filecreate fh 'a.txt'
filewrite fh 'abc'
fileclose fh
filestat 'a.txt' size mtime drive  ; => result = 0, size = 3
strlen mtime  ; => result = 19
filedelete 'a.txt'
filestat 'a.txt' size  ; => result = -1, size = 3
```

## See also

- [filesearch](./command_filesearch.md)
- [filetruncate](./command_filetruncate.md)
- [TTL command reference](./command.md)
