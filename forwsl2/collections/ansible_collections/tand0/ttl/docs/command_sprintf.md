# sprintf

## Command name

- `sprintf`

## Syntax

```text
sprintf <format> [<argument> ...]
```

| Parameter | Description |
| --- | --- |
| `format` | Format string. |
| `argument` | Values to embed. The number and types must match the format. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'sprintf' strExpression (strExpression|p11Expression)*
```

## Description of this command

- Creates a string from the format and sets it in the system variable `inputstr`. `result` is set to 0.
- The format is processed by the `%` operator of Python. `%d`, `%x`, `%X`, `%o`, `%c`, `%s`, width, `0` and `-` can be used.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
sprintf '%05d' 12
sprintf '%s=%d' name value
```

## Remarks

- If the format does not match the arguments, an error occurs and the macro stops. An error code is not set in `result`.

## Example

```text
sprintf '%05d|%x|%-4s|%c' 12 255 'ab' 65  ; => result = 0, inputstr = '00012|ff|ab  |A'
```

## See also

- [sprintf2](./command_sprintf2.md)
- [int2str](./command_int2str.md)
- [code2str](./command_code2str.md)
- [TTL command reference](./command.md)
