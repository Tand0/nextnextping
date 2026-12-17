# uptime

## Command name

- `uptime`

## Syntax

```text
uptime <intvar>
```

| Parameter | Description |
| --- | --- |
| `intvar` | Integer variable that receives the time. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'uptime' keyword
```

## Description of this command

- Gets the time since the OS was started, in milliseconds.

### Differences between Windows and WSL

- On Windows, it is the time since Windows was started. On WSL, it is the time since WSL was started, so the values are different even on the same PC.

## Input examples

```text
uptime t
```

## Remarks

- None.

## Example

```text
uptime t1
mpause 100
uptime t2
flag = (t2 > t1)  ; => flag = 1
```

## See also

- [gettime](./command_gettime.md)
- [mpause](./command_mpause.md)
- [TTL command reference](./command.md)
