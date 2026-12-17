# expandenv

## Command name

- `expandenv`

## Syntax

```text
expandenv <strvar> [<string>]
```

| Parameter | Description |
| --- | --- |
| `strvar` | String variable that receives the result. |
| `string` | String that contains environment variables. If it is omitted, the value of `strvar` is used. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'expandenv' keyword strExpression?
```

## Description of this command

- Replaces environment variables such as `%TEMP%` in a string with their values.

### Differences between Windows and WSL

- On Windows, all environment variables can be used. Unknown names are left as they are. `$NAME` is also replaced.
- On WSL, only the following names are replaced. They are not case-sensitive.

    | Name | Value on WSL |
    | --- | --- |
    | `%windir%` | `c:\windows` |
    | `%systemroot%` | `/root` |
    | `%programfiles%`, `%programfiles(x86)%`, `%computerprogramfiles%`, `%appdata%`, `%localappdata%` | `/usr/local` |
    | `%temp%`, `%tmp%` | `/tmp` |
    | `%userprofile%`, `%public%` | Value of `HOME` |
    | `%computername%` | Host name |
    | `%username%` | User name |
    | `%path%` | Value of `PATH` |

- On WSL, other names are not replaced, but they are converted to lowercase. For example, `%FOO%` becomes `%foo%`.

## Input examples

```text
expandenv path '%TEMP%'
expandenv path
```

## Remarks

- To read any environment variable on WSL, use `getenv`.

## Example

```text
path = '%windir%'
expandenv path
strscan path '%'  ; => result = 0
expandenv name '%TEMP%'
strscan name '%'  ; => result = 0
```

## See also

- [getenv](./command_getenv.md)
- [setenv](./command_setenv.md)
- [TTL command reference](./command.md)
