# filetruncate

## Command name

- `filetruncate`

## Syntax

```text
filetruncate <filename> <size>
```

| Parameter | Description |
| --- | --- |
| `filename` | File to change. |
| `size` | New size in bytes. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'filetruncate' strExpression p11Expression
```

## Description of this command

- Changes the size of a file.
- If the file becomes larger, zeros (0x00) are added to the end. If the file does not exist, it is created.
- `result` is set to 0 on success and to -1 on failure.

### Differences between Windows and WSL

- On Windows, the path is used with `\` separators. On WSL, `\` is converted to `/`, and a path with a drive letter such as `c:\work` is converted to `/mnt/c/work`.

## Input examples

```text
filetruncate 'a.dat' 100
```

## Remarks

- On WSL, write the drive letter in lowercase. `C:\work` is converted to `/mnt/C/work`, which normally does not exist.

## Example

```text
filetruncate 'a.dat' 20  ; => result = 0
filetruncate 'a.dat' 10  ; => result = 0
filestat 'a.dat' size  ; => size = 10
filedelete 'a.dat'
```

## See also

- [filestat](./command_filestat.md)
- [filecreate](./command_filecreate.md)
- [TTL command reference](./command.md)
