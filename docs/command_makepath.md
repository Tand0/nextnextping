# makepath

## Command name

- `makepath`

## Syntax

```text
makepath <strvar> <dir> <name>
```

| Parameter | Description |
| --- | --- |
| `strvar` | String variable that receives the path. |
| `dir` | Folder. |
| `name` | File name. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'makepath' keyword strExpression strExpression
```

## Description of this command

- Joins a folder and a file name into a path. The path does not have to exist.
- If `dir` is a relative path, it is converted to an absolute path.

### Differences between Windows and WSL

- On Windows, the path is used with `\` separators. On WSL, `\` is converted to `/`, and a path with a drive letter such as `c:\work` is converted to `/mnt/c/work`. Therefore, the result is also different, as shown in the example.

## Input examples

```text
makepath path 'c:\work' 'a.txt'
```

## Remarks

- The file name is not converted on WSL. Do not include `\` in `name`.
- On WSL, write the drive letter in lowercase. `C:\work` is converted to `/mnt/C/work`, which normally does not exist.

## Example

```text
makepath path 'c:\work' 'a.txt'
path1 = path  ; => (Windows) path1 = 'c:\work\a.txt'
path2 = path  ; => (WSL) path2 = '/mnt/c/work/a.txt'
```

## See also

- [dirname](./command_dirname.md)
- [basename](./command_basename.md)
- [getdir](./command_getdir.md)
- [TTL command reference](./command.md)
