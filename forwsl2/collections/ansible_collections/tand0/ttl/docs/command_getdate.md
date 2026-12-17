# getdate

## Command name

- `getdate`

## Syntax

```text
getdate <strvar> [<format> [<timezone>]]
```

| Parameter | Description |
| --- | --- |
| `strvar` | String variable that receives the result. |
| `format` | Format. The default is `%Y-%m-%d`. |
| `timezone` | Time zone name such as `Asia/Tokyo` or `UTC`. If it is omitted, local time is used. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'getdate' keyword (strExpression strExpression? )?
```

## Description of this command

- Gets the current date as a string.
- The format is that of `strftime` of Python. The main specifiers are `%Y` (year), `%m` (month), `%d` (day), `%H` (hour), `%M` (minute), `%S` (second) and `%a` (day of the week).

### Differences between Windows and WSL

- For time zone names, WSL uses the data of the OS. Windows has no such data, so the Python package `tzdata` is required.

## Input examples

```text
getdate s
getdate s '%Y%m%d-%H%M%S'
getdate s '%H:%M' 'UTC'
```

## Remarks

- `getdate` and `gettime` differ only in the default format.
- If the time zone name is wrong, an error occurs and the macro stops. Abbreviations such as `JST` cannot be used.

## Example

```text
getdate s
strlen s  ; => result = 10
getdate s '%Y%m%d-%H%M%S'
strlen s  ; => result = 15
```

## See also

- [gettime](./command_gettime.md)
- [uptime](./command_uptime.md)
- [TTL command reference](./command.md)
