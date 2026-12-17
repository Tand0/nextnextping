# filerename

## Command name

- `filerename`

## Syntax

```text
filerename <source> <destination>
```

| Parameter | Description |
| --- | --- |
| `source` | Current file name. |
| `destination` | New file name. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'filerename' strExpression strExpression
```

## Description of this command

- Renames a file. If the destination exists, it is deleted first.
- `result` is set to one of the following values.

    | result | Meaning |
    | --- | --- |
    | 0 | Success |
    | 1 | Failed, the source does not exist, or the two names are the same |

### Differences between Windows and WSL

- On Windows, the path is used with `\` separators. On WSL, `\` is converted to `/`, and a path with a drive letter such as `c:\work` is converted to `/mnt/c/work`.

## Input examples

```text
filerename 'a.txt' 'b.txt'
```

## Remarks

- Note that 0 means success, unlike `filecopy`.
- Close the file with `fileclose` before renaming it.
- On WSL, write the drive letter in lowercase. `C:\work` is converted to `/mnt/C/work`, which normally does not exist.

## Example

```text
filecreate fh 'a.txt'
filewrite fh 'abc'
fileclose fh
filerename 'a.txt' 'b.txt'  ; => result = 0
filerename 'a.txt' 'c.txt'  ; => result = 1
filedelete 'b.txt'
```

## See also

- [filecopy](./command_filecopy.md)
- [filedelete](./command_filedelete.md)
- [TTL command reference](./command.md)
