# filedelete

## Command name

- `filedelete`

## Syntax

```text
filedelete <filename>
```

| Parameter | Description |
| --- | --- |
| `filename` | File to delete. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'filedelete' strExpression
```

## Description of this command

- Deletes a file.
- `result` is set to one of the following values.

    | result | Meaning |
    | --- | --- |
    | 1 | Deleted |
    | 0 | Failed, or the file does not exist |

### Differences between Windows and WSL

- On Windows, the path is used with `\` separators. On WSL, `\` is converted to `/`, and a path with a drive letter such as `c:\work` is converted to `/mnt/c/work`.

## Input examples

```text
filedelete 'a.txt'
```

## Remarks

- Folders cannot be deleted. Use `folderdelete`.
- Close the file with `fileclose` before deleting it.
- On WSL, write the drive letter in lowercase. `C:\work` is converted to `/mnt/C/work`, which normally does not exist.

## Example

```text
filecreate fh 'a.txt'
filewrite fh 'abc'
fileclose fh
filedelete 'a.txt'  ; => result = 1
filedelete 'a.txt'  ; => result = 0
```

## See also

- [folderdelete](./command_folderdelete.md)
- [filesearch](./command_filesearch.md)
- [TTL command reference](./command.md)
