# folderdelete

## Command name

- `folderdelete`

## Syntax

```text
folderdelete <folder name>
```

| Parameter | Description |
| --- | --- |
| `folder name` | Folder to delete. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'folderdelete' strExpression
```

## Description of this command

- Deletes an empty folder.
- `result` is set to one of the following values.

    | result | Meaning |
    | --- | --- |
    | 0 | Success |
    | 2 | Failed. The folder does not exist or is not empty. |

### Differences between Windows and WSL

- On Windows, the path is used with `\` separators. On WSL, `\` is converted to `/`, and a path with a drive letter such as `c:\work` is converted to `/mnt/c/work`.

## Input examples

```text
folderdelete 'logs'
```

## Remarks

- The value of `result` was changed in version 1.33 to match Tera Term. It was 1 on success and 0 on failure in earlier versions.
- On WSL, write the drive letter in lowercase. `C:\work` is converted to `/mnt/C/work`, which normally does not exist.

## Example

```text
foldercreate 'work'
folderdelete 'work'  ; => result = 0
folderdelete 'work'  ; => result = 2
```

## See also

- [foldercreate](./command_foldercreate.md)
- [foldersearch](./command_foldersearch.md)
- [filedelete](./command_filedelete.md)
- [TTL command reference](./command.md)
