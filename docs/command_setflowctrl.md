# setflowctrl

## Command name

- `setflowctrl`

## Syntax

```text
setflowctrl <value>
```

| Parameter | Description |
| --- | --- |
| `value` | Flow control method. The initial value is 3. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'setflowctrl' p11Expression
```

## Description of this command

- Sets the flow control of the next serial connection.

    | value | Meaning |
    | --- | --- |
    | 1 | XON/XOFF |
    | 2 | RTS/CTS |
    | 3 | Follow the values of `setrts` and `setdtr` |
    | 4 | DSR/DTR |
    | Others | None |

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
setflowctrl 2
```

## Remarks

- A port that is already open does not change. Execute this command before `connect`.

## Example

```text
; Requires a serial port.
setspeed 9600
setflowctrl 1
connect '/C=COM4'
```

## See also

- [setdtr](./command_setdtr.md)
- [setrts](./command_setrts.md)
- [setspeed](./command_setspeed.md)
- [connect](./command_connect.md)
- [TTL command reference](./command.md)
