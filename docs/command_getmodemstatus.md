# getmodemstatus

## Command name

- `getmodemstatus`

## Syntax

```text
getmodemstatus <intvar>
```

| Parameter | Description |
| --- | --- |
| `intvar` | Integer variable that receives the status. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'getmodemstatus' keyword
```

## Description of this command

- Gets the status of the modem signals of a serial connection. `result` is set to 1.
- The value is the sum of the following: 1 = CTS, 2 = DSR, 4 = RING, 8 = CD.
- If the connection is not serial, `intvar` and `result` are set to 0.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
getmodemstatus status
```

## Remarks

- Known problem: on a serial port that supports modem signals, this command currently stops the macro with the error `'bool' object is not callable`.

## Example

```text
getmodemstatus status  ; => result = 0, status = 0
```

## See also

- [connect](./command_connect.md)
- [setdtr](./command_setdtr.md)
- [setrts](./command_setrts.md)
- [setflowctrl](./command_setflowctrl.md)
- [TTL command reference](./command.md)
