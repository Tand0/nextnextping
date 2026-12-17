# foldersearch

## Command name

- `foldersearch`

## Syntax

```text
foldersearch <folder name>
```

| Parameter | Description |
| --- | --- |
| `folder name` | Folder to look for. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'foldersearch' strExpression
```

## Description of this command

- Checks whether a folder exists.
- `result` is set to one of the following values.

    | result | Meaning |
    | --- | --- |
    | 1 | Exists |
    | 0 | Does not exist, or it is a file |

### Differences between Windows and WSL

- On Windows, the path is used with `\` separators. On WSL, `\` is converted to `/`, and a path with a drive letter such as `c:\work` is converted to `/mnt/c/work`.
- File names are not case-sensitive on Windows. On WSL, they follow the file system. Files on the Linux file system are case-sensitive, and files under `/mnt/c` are normally not.

## Input examples

```text
foldersearch 'logs'
```

## Remarks

- On WSL, write the drive letter in lowercase. `C:\work` is converted to `/mnt/C/work`, which normally does not exist.

## Example

```text
foldersearch 'none'  ; => result = 0
foldersearch '.'  ; => result = 1
```

## See also

- [filesearch](./command_filesearch.md)
- [foldercreate](./command_foldercreate.md)
- [TTL command reference](./command.md)
