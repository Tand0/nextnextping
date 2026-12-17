# filecopy

## Command name

- `filecopy`

## Syntax

```text
filecopy <source> <destination>
```

| Parameter | Description |
| --- | --- |
| `source` | File to copy. |
| `destination` | Name of the new file. A folder name cannot be specified. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'filecopy' strExpression strExpression
```

## Description of this command

- Copies a file. If the destination exists, it is overwritten.
- `result` is set to one of the following values.

    | result | Meaning |
    | --- | --- |
    | 1 | Success |
    | 0 | Failed, or the two files are the same |

### Differences between Windows and WSL

- On Windows, the path is used with `\` separators. On WSL, `\` is converted to `/`, and a path with a drive letter such as `c:\work` is converted to `/mnt/c/work`.

## Input examples

```text
filecopy 'a.txt' 'b.txt'
```

## Remarks

- Only the contents are copied. Dates and attributes are not copied.
- On WSL, write the drive letter in lowercase. `C:\work` is converted to `/mnt/C/work`, which normally does not exist.

## Example

```text
filecreate fh 'a.txt'
filewrite fh 'abc'
fileclose fh
filecopy 'a.txt' 'b.txt'  ; => result = 1
filecopy 'none.txt' 'c.txt'  ; => result = 0
filedelete 'a.txt'
filedelete 'b.txt'
```

## See also

- [filerename](./command_filerename.md)
- [fileconcat](./command_fileconcat.md)
- [filedelete](./command_filedelete.md)
- [TTL command reference](./command.md)
