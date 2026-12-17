# gettime

## Command name

- `gettime`

## Syntax

```text
gettime <strvar> [<format>] [<timezone>]
```

| Parameter | Description |
| --- | --- |
| `strvar` | String variable that receives the result. |
| `format` | Format. The default is `%H:%M:%S`. |
| `timezone` | Time zone name such as `Asia/Tokyo` or `UTC`. If it is omitted, local time is used. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'gettime' keyword strExpression? strExpression?
```

## Description of this command

- Gets the current time as a string.
- The format is that of `strftime` of Python. The main specifiers are `%Y` (year), `%m` (month), `%d` (day), `%H` (hour), `%M` (minute), `%S` (second) and `%a` (day of the week).

### Differences between Windows and WSL

- For time zone names, WSL uses the data of the OS. Windows has no such data, so the Python package `tzdata` is required.

## Input examples

```text
gettime s
gettime s '%Y%m%d-%H%M%S'
gettime s '%H:%M' 'UTC'
```

## Remarks

- `getdate` and `gettime` differ only in the default format.
- If the time zone name is wrong, an error occurs and the macro stops. Abbreviations such as `JST` cannot be used.

## Example

```text
gettime s
strlen s  ; => result = 8
gettime s '%Y%m%d-%H%M%S'
strlen s  ; => result = 15
```

## See also

- [getdate](./command_getdate.md)
- [uptime](./command_uptime.md)
- [TTL command reference](./command.md)
