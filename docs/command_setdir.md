# setdir

## Command name

- `setdir`

## Syntax

```text
setdir <path>
```

| Parameter | Description |
| --- | --- |
| `path` | Folder to move to. An absolute path or a path relative to the current folder. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'setdir' strExpression
```

## Description of this command

- Changes the current folder of the macro.
- `changedir` and `setdir` are the same command in this application.
- `result` is not changed.

### Differences between Windows and WSL

- On WSL, the path is NOT converted by this command. Use a Linux path such as `/mnt/c/work`. `c:\work` and `a\b` work on Windows only.

## Input examples

```text
setdir 'logs'
setdir '..'
```

## Remarks

- If the folder does not exist, an error occurs and the macro stops.
- The original folder is restored when the macro ends.

## Example

```text
foldercreate 'work'
setdir 'work'
getdir path
basename name path  ; => name = 'work'
setdir '..'
folderdelete 'work'  ; => result = 0
```

## See also

- [changedir](./command_changedir.md)
- [getdir](./command_getdir.md)
- [foldercreate](./command_foldercreate.md)
- [TTL command reference](./command.md)
