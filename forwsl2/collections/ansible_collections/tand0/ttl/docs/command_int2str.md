# int2str

## Command name

- `int2str`

## Syntax

```text
int2str <strvar> <integer>
```

| Parameter | Description |
| --- | --- |
| `strvar` | String variable that receives the result. |
| `integer` | Integer to convert. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'int2str' keyword p11Expression
```

## Description of this command

- Converts an integer to a decimal string. `result` is not changed.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
int2str s 123
```

## Remarks

- None.

## Example

```text
int2str s (100 + 23)  ; => s = '123'
```

## See also

- [str2int](./command_str2int.md)
- [sprintf2](./command_sprintf2.md)
- [TTL command reference](./command.md)
