# fileconcat

## Command name

- `fileconcat`

## Syntax

```text
fileconcat <file1> <file2>
```

| Parameter | Description |
| --- | --- |
| `file1` | File to append to. |
| `file2` | File to be appended. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'fileconcat' strExpression strExpression
```

## Description of this command

- Appends the contents of `file2` to the end of `file1`. If `file1` does not exist, it is created.
- `result` is set to one of the following values.

    | result | Meaning |
    | --- | --- |
    | 1 | Success |
    | 0 | Failed, or the two files are the same |

### Differences between Windows and WSL

- On Windows, the path is used with `\` separators. On WSL, `\` is converted to `/`, and a path with a drive letter such as `c:\work` is converted to `/mnt/c/work`.

## Input examples

```text
fileconcat 'all.txt' 'part.txt'
```

## Remarks

- On WSL, write the drive letter in lowercase. `C:\work` is converted to `/mnt/C/work`, which normally does not exist.

## Example

```text
filecreate fh 'a.txt'
filewrite fh 'abc'
fileclose fh
filecopy 'a.txt' 'b.txt'
fileconcat 'a.txt' 'b.txt'  ; => result = 1
filestat 'a.txt' size  ; => size = 6
filedelete 'a.txt'
filedelete 'b.txt'
```

## See also

- [filecopy](./command_filecopy.md)
- [filerename](./command_filerename.md)
- [TTL command reference](./command.md)
