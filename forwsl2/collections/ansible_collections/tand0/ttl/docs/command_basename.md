# basename

## Command name

- `basename`

## Syntax

```text
basename <strvar> <path>
```

| Parameter | Description |
| --- | --- |
| `strvar` | String variable that receives the result. |
| `path` | Path of a file or a folder. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'basename' keyword strExpression
```

## Description of this command

- Extracts the file name from a path. A separator at the end of the path is ignored.
- Both `\` and `/` can be used as separators. The file does not have to exist.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
basename name 'c:\teraterm\test.txt'
```

## Remarks

- None.

## Example

```text
basename name 'c:\teraterm\test.txt'  ; => name = 'test.txt'
basename name 'c:\teraterm\'  ; => name = 'teraterm'
```

## See also

- [dirname](./command_dirname.md)
- [makepath](./command_makepath.md)
- [TTL command reference](./command.md)
