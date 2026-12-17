# filecreate

## Command name

- `filecreate`

## Syntax

```text
filecreate <file handle> <filename>
```

| Parameter | Description |
| --- | --- |
| `file handle` | Variable name that identifies the file. |
| `filename` | File to create. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'filecreate' keyword strExpression
```

## Description of this command

- Prepares a new file for writing. If the file exists, its contents are lost at the first write.
- The file is not created until something is written to it.
- `result` is not changed.

### Differences between Windows and WSL

- On Windows, the path is used with `\` separators. On WSL, `\` is converted to `/`, and a path with a drive letter such as `c:\work` is converted to `/mnt/c/work`.

## Input examples

```text
filecreate fh 'data.txt'
```

## Remarks

- The variable name itself is used as the file handle. No value is set in the variable.
- If the file cannot be created, an error occurs and the macro stops at the first write.
- On WSL, write the drive letter in lowercase. `C:\work` is converted to `/mnt/C/work`, which normally does not exist.

## Example

```text
filecreate fh 'sample.txt'
filesearch 'sample.txt'  ; => result = 0
filewriteln fh 'abc'
fileclose fh
filesearch 'sample.txt'  ; => result = 1
filedelete 'sample.txt'
```

## See also

- [fileopen](./command_fileopen.md)
- [filewrite](./command_filewrite.md)
- [filewriteln](./command_filewriteln.md)
- [fileclose](./command_fileclose.md)
- [TTL command reference](./command.md)
