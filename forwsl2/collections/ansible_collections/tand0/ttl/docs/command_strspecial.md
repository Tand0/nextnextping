# strspecial

## Command name

- `strspecial`

## Syntax

```text
strspecial <strvar> [<string>]
```

| Parameter | Description |
| --- | --- |
| `strvar` | String variable that receives the result. |
| `string` | String to convert. If it is omitted, the value of `strvar` is used. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'strspecial' keyword strExpression?
```

## Description of this command

- Converts escape sequences in a string to the actual characters.
- The escape sequences of Python can be used, such as `\n`, `\r`, `\t`, `\\`, `\ooo` (octal) and `\xhh` (hexadecimal).

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
strspecial s 'a\tb\n'
```

## Remarks

- Non-ASCII characters such as Japanese are garbled by this command.

## Example

```text
strspecial s '\x41\102C'  ; => s = 'ABC'
t = 'a\nb'
strspecial t
strlen t  ; => result = 3
```

## See also

- [strtrim](./command_strtrim.md)
- [code2str](./command_code2str.md)
- [TTL command reference](./command.md)
