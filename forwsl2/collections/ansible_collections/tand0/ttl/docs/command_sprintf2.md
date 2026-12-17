# sprintf2

## Command name

- `sprintf2`

## Syntax

```text
sprintf2 <strvar> <format> [<argument> ...]
```

| Parameter | Description |
| --- | --- |
| `strvar` | String variable that receives the result. |
| `format` | Format string. |
| `argument` | Values to embed. The number and types must match the format. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'sprintf2' keyword strExpression (strExpression|p11Expression)*
```

## Description of this command

- Creates a string from the format and sets it in `strvar`. `result` is set to 0.
- The format is processed by the `%` operator of Python. `%d`, `%x`, `%X`, `%o`, `%c`, `%s`, width, `0` and `-` can be used.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
sprintf2 s '%05d' 12
sprintf2 s '%s=%d' name value
```

## Remarks

- If the format does not match the arguments, an error occurs and the macro stops. An error code is not set in `result`.

## Example

```text
sprintf2 s '%05d|%x|%-4s|%c' 12 255 'ab' 65  ; => result = 0, s = '00012|ff|ab  |A'
```

## See also

- [sprintf](./command_sprintf.md)
- [int2str](./command_int2str.md)
- [code2str](./command_code2str.md)
- [TTL command reference](./command.md)
