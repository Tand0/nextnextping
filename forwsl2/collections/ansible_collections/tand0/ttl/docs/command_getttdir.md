# getttdir

## Command name

- `getttdir`

## Syntax

```text
getttdir <strvar>
```

| Parameter | Description |
| --- | --- |
| `strvar` | String variable that receives the path. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'getttdir' keyword
```

## Description of this command

- Gets the folder in which the application was started. It does not change even if `setdir` is executed.

### Differences between Windows and WSL

- The result is a path such as `C:\work` on Windows and `/mnt/c/work` on WSL.

## Input examples

```text
getttdir dir
```

## Remarks

- Unlike Tera Term, it is not the folder in which the program is installed.

## Example

```text
getttdir dir
getdir cur
strcompare dir cur  ; => result = 0
```

## See also

- [getdir](./command_getdir.md)
- [setdir](./command_setdir.md)
- [TTL command reference](./command.md)
