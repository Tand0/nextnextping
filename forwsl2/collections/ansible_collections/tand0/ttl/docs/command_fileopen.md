# fileopen

## Command name

- `fileopen`

## Syntax

```text
fileopen <file handle> <filename> <append flag> [<readonly flag>]
```

| Parameter | Description |
| --- | --- |
| `file handle` | Variable name that identifies the file. |
| `filename` | File to open. |
| `append flag` | Used only for writing. 0: overwrite. Other than 0: append. |
| `readonly flag` | Ignored. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'fileopen' keyword strExpression p11Expression p11Expression?
```

## Description of this command

- Prepares a file for reading or writing. The file is actually opened by the first command that uses it.
- If the first command is a read command, the file is opened for reading from the beginning. `append flag` is ignored.
- If the first command is a write command, the file is opened for writing. If `append flag` is 0, the existing contents are lost.
- `result` is not changed.

### Differences between Windows and WSL

- On Windows, the path is used with `\` separators. On WSL, `\` is converted to `/`, and a path with a drive letter such as `c:\work` is converted to `/mnt/c/work`.

## Input examples

```text
fileopen fh 'data.txt' 0
fileopen fh 'data.txt' 1
```

## Remarks

- You cannot both read and write after one `fileopen`. Close the file and open it again.
- If the file does not exist, an error occurs and the macro stops at the first read. Check it with `filesearch` first.
- If the same file handle is already in use, the previous file is closed.
- The variable name itself is used as the file handle. No value is set in the variable.
- On WSL, write the drive letter in lowercase. `C:\work` is converted to `/mnt/C/work`, which normally does not exist.

## Example

```text
fileopen fh 'sample.txt' 0
filewriteln fh 'line1'
fileclose fh
fileopen fh 'sample.txt' 1
filewriteln fh 'line2'
fileclose fh
fileopen fh 'sample.txt' 0
filereadln fh line  ; => line = 'line1'
filereadln fh line  ; => line = 'line2'
fileclose fh
filedelete 'sample.txt'
```

## See also

- [filecreate](./command_filecreate.md)
- [fileclose](./command_fileclose.md)
- [filereadln](./command_filereadln.md)
- [fileread](./command_fileread.md)
- [filewrite](./command_filewrite.md)
- [filewriteln](./command_filewriteln.md)
- [TTL command reference](./command.md)
