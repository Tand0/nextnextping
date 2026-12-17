# str2code

## Command name

- `str2code`

## Syntax

```text
str2code <intvar> <string>
```

| Parameter | Description |
| --- | --- |
| `intvar` | Integer variable that receives the result. |
| `string` | String to convert. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'str2code' keyword strExpression
```

## Description of this command

- Converts a string to character codes. For example, `AB` becomes `$4142`.
- All characters are used. The size of the integer is not limited.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
str2code n 'A'
```

## Remarks

- For non-ASCII characters, the Unicode code point is used.
- If the string is empty, an empty string is set instead of an integer.

## Example

```text
str2code n 'A'  ; => n = 65
str2code n 'AB'  ; => n = 16706
```

## See also

- [code2str](./command_code2str.md)
- [str2int](./command_str2int.md)
- [TTL command reference](./command.md)
