# code2str

## Command name

- `code2str`

## Syntax

```text
code2str <strvar> <code>
```

| Parameter | Description |
| --- | --- |
| `strvar` | String variable that receives the result. |
| `code` | Character code. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'code2str' keyword p11Expression
```

## Description of this command

- Converts a character code to a string.
- If the value is larger than 255, it is divided into bytes and each byte becomes one character, starting from the highest byte.
- If the value is 0, an empty string is set.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
code2str s 65
code2str s $4142
```

## Remarks

- Japanese characters cannot be created from a code, because the value is divided into bytes.

## Example

```text
code2str s 65  ; => s = 'A'
code2str s $4142  ; => s = 'AB'
code2str s 0  ; => s = ''
```

## See also

- [str2code](./command_str2code.md)
- [int2str](./command_int2str.md)
- [sprintf](./command_sprintf.md)
- [TTL command reference](./command.md)
