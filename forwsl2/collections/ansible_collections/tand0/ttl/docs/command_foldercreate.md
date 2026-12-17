# foldercreate

## Command name

- `foldercreate`

## Syntax

```text
foldercreate <folder name>
```

| Parameter | Description |
| --- | --- |
| `folder name` | Folder to create. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'foldercreate' strExpression
```

## Description of this command

- Creates a folder.
- `result` is set to one of the following values.

    | result | Meaning |
    | --- | --- |
    | 0 | Success |
    | 2 | Failed. The folder already exists, or the parent folder does not exist. |

### Differences between Windows and WSL

- On Windows, the path is used with `\` separators. On WSL, `\` is converted to `/`, and a path with a drive letter such as `c:\work` is converted to `/mnt/c/work`.

## Input examples

```text
foldercreate 'logs'
```

## Remarks

- Only one level can be created at a time.
- The value of `result` was changed in version 1.33 to match Tera Term. It was 1 on success and 0 on failure in earlier versions.
- On WSL, write the drive letter in lowercase. `C:\work` is converted to `/mnt/C/work`, which normally does not exist.

## Example

```text
foldercreate 'work'  ; => result = 0
foldercreate 'work'  ; => result = 2
folderdelete 'work'
```

## See also

- [folderdelete](./command_folderdelete.md)
- [foldersearch](./command_foldersearch.md)
- [TTL command reference](./command.md)
