# dirname

## Command name

- `dirname`

## Syntax

```text
dirname <strvar> <path>
```

| Parameter | Description |
| --- | --- |
| `strvar` | String variable that receives the result. |
| `path` | Path of a file or a folder. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'dirname' keyword strExpression
```

## Description of this command

- Extracts the folder name from a path. The folder does not have to exist.
- If the path has no folder part, `.` is set.

### Differences between Windows and WSL

- On Windows, the path is used with `\` separators. On WSL, `\` is converted to `/`, and a path with a drive letter such as `c:\work` is converted to `/mnt/c/work`. Therefore, the result is also different, as shown in the example.

## Input examples

```text
dirname dir 'c:\teraterm\test.txt'
```

## Remarks

- On WSL, write the drive letter in lowercase. `C:\work` is converted to `/mnt/C/work`, which normally does not exist.

## Example

```text
dirname dir 'c:\teraterm\test.txt'
dir1 = dir  ; => (Windows) dir1 = 'c:\teraterm'
dir2 = dir  ; => (WSL) dir2 = '/mnt/c/teraterm'
dirname dir 'test.txt'  ; => dir = '.'
```

## See also

- [basename](./command_basename.md)
- [makepath](./command_makepath.md)
- [TTL command reference](./command.md)
