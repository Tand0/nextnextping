# str2int

## Command name

- `str2int`

## Syntax

```text
str2int <intvar> <string>
```

| Parameter | Description |
| --- | --- |
| `intvar` | Integer variable that receives the result. |
| `string` | String that represents a decimal integer. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'str2int' keyword strExpression
```

## Description of this command

- Converts a decimal string to an integer.
- `result` is not changed.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
str2int n '123'
```

## Remarks

- If the string is not a decimal integer, an error occurs and the macro stops. `result` does not show success or failure.
- Hexadecimal strings such as `$1F` and `0x1F` cannot be converted.

## Example

```text
str2int n '123'  ; => n = 123
str2int n '-5'  ; => n = -5
```

## See also

- [int2str](./command_int2str.md)
- [str2code](./command_str2code.md)
- [TTL command reference](./command.md)
