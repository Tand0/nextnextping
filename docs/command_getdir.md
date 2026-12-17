# getdir

## Command name

- `getdir`

## Syntax

```text
getdir <strvar>
```

| Parameter | Description |
| --- | --- |
| `strvar` | String variable that receives the path. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'getdir' keyword
```

## Description of this command

- Gets the absolute path of the current folder.

### Differences between Windows and WSL

- The result is a path such as `C:\work` on Windows and `/mnt/c/work` on WSL.

## Input examples

```text
getdir path
```

## Remarks

- The initial value is the folder in which the application was started, not the folder of the macro file.

## Example

```text
foldercreate 'work'
setdir 'work'
getdir path
basename name path  ; => name = 'work'
setdir '..'
folderdelete 'work'
```

## See also

- [setdir](./command_setdir.md)
- [getttdir](./command_getttdir.md)
- [TTL command reference](./command.md)
