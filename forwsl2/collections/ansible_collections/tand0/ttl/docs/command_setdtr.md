# setdtr

## Command name

- `setdtr`

## Syntax

```text
setdtr <flag>
```

| Parameter | Description |
| --- | --- |
| `flag` | 0: do not use DTR/DSR flow control. Other than 0: use it. The initial value is 0. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'setdtr' p11Expression
```

## Description of this command

- Sets whether the next serial connection uses DTR/DSR flow control.
- The value is used only when `setflowctrl` is 3 (the initial value).

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
setdtr 1
```

## Remarks

- Unlike Tera Term, the signal of a port that is already open is not changed. Execute this command before `connect`.

## Example

```text
; Requires a serial port.
setflowctrl 3
setdtr 1
connect '/C=COM4'
```

## See also

- [setrts](./command_setrts.md)
- [setflowctrl](./command_setflowctrl.md)
- [connect](./command_connect.md)
- [TTL command reference](./command.md)
