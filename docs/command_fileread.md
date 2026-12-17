# fileread

## Command name

- `fileread`

## Syntax

```text
fileread <file handle> <read byte> <strvar>
```

| Parameter | Description |
| --- | --- |
| `file handle` | Variable used in `fileopen`. |
| `read byte` | Number of bytes to read. |
| `strvar` | String variable that receives the data. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'fileread' keyword p11Expression keyword
```

## Description of this command

- Reads the specified number of bytes from a file. Line breaks are not removed.
- `result` is always set to 1. At the end of the file, `strvar` becomes an empty string.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
fileread fh 100 data
```

## Remarks

- Use `strlen` to detect the end of the file, because `result` does not show it.
- The data is read as UTF-8. If a multi-byte character is divided by the read size, it is not read correctly.

## Example

```text
filecreate fh 'sample.txt'
filewrite fh 'abcdef'
fileclose fh
fileopen fh 'sample.txt' 0
fileread fh 4 s  ; => s = 'abcd'
fileread fh 4 s  ; => s = 'ef'
fileread fh 4 s  ; => s = '', result = 1
fileclose fh
filedelete 'sample.txt'
```

## See also

- [fileopen](./command_fileopen.md)
- [filereadln](./command_filereadln.md)
- [TTL command reference](./command.md)
