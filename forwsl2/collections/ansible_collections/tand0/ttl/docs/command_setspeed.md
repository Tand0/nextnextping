# setspeed

## Command name

- `setspeed`

## Syntax

```text
setspeed <speed>
```

| Parameter | Description |
| --- | --- |
| `speed` | Speed in bps. The initial value is 9600. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'setspeed' p11Expression
```

## Description of this command

- Sets the speed of the serial port.
- The value is used by the next `connect '/C=...'`.
- `setbaud` and `setspeed` are the same command. `result` is not changed.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
setspeed 115200
```

## Remarks

- Unlike Tera Term, the speed of a port that is already open does not change. Execute this command before `connect`.

## Example

```text
; Requires a serial port.
setspeed 115200
connect '/C=COM4'
```

## See also

- [setbaud](./command_setbaud.md)
- [connect](./command_connect.md)
- [setflowctrl](./command_setflowctrl.md)
- [TTL command reference](./command.md)
