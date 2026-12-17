# filesearch

## Command name

- `filesearch`

## Syntax

```text
filesearch <filename>
```

| Parameter | Description |
| --- | --- |
| `filename` | File to look for. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'filesearch' strExpression
```

## Description of this command

- Checks whether a file exists.
- `result` is set to one of the following values.

    | result | Meaning |
    | --- | --- |
    | 1 | Exists |
    | 0 | Does not exist |

### Differences between Windows and WSL

- On Windows, the path is used with `\` separators. On WSL, `\` is converted to `/`, and a path with a drive letter such as `c:\work` is converted to `/mnt/c/work`.
- File names are not case-sensitive on Windows. On WSL, they follow the file system. Files on the Linux file system are case-sensitive, and files under `/mnt/c` are normally not.

## Input examples

```text
filesearch 'a.txt'
```

## Remarks

- 1 is also returned for a folder. Wildcards cannot be used.
- On WSL, write the drive letter in lowercase. `C:\work` is converted to `/mnt/C/work`, which normally does not exist.

## Example

```text
filesearch 'none.txt'  ; => result = 0
filecreate fh 'a.txt'
filewrite fh 'abc'
fileclose fh
filesearch 'a.txt'  ; => result = 1
filedelete 'a.txt'
```

## See also

- [foldersearch](./command_foldersearch.md)
- [findfirst, findnext, findclose](./command_findoperations.md)
- [TTL command reference](./command.md)
