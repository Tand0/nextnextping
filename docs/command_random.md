# random

## Command name

- `random`

## Syntax

```text
random <intvar> <max>
```

| Parameter | Description |
| --- | --- |
| `intvar` | Integer variable that receives the result. |
| `max` | Maximum value. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'random' keyword p11Expression
```

## Description of this command

- Gets a random integer from 0 to `max`. Both ends are included.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
random n 99
```

## Remarks

- Do not use it to create passwords or keys.
- If `max` is negative, an error occurs and the macro stops.

## Example

```text
random n 5
flag = (n >= 0) && (n <= 5)  ; => flag = 1
random n 0  ; => n = 0
```

## See also

- [uptime](./command_uptime.md)
- [TTL command reference](./command.md)
