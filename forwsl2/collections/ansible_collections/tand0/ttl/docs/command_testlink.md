# testlink

## Command name

- `testlink`

## Syntax

```text
testlink
```

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'testlink'
```

## Description of this command

- Checks the connection and sets `result`.

    | result | Meaning |
    | --- | --- |
    | 0 | Not connected |
    | 2 | Connected |

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
testlink
```

## Remarks

- 1 is never returned.
- On a telnet connection, a disconnection by the other side is detected when data is read. Call `flushrecv` before this command.
- In version 1.34 and earlier, 2 was returned on an SSH connection even if the other side had closed the connection.

## Example

```text
testlink  ; => result = 0
if result <> 2 then
    dispstr 'not connected'#13#10
endif
```

## See also

- [connect](./command_connect.md)
- [disconnect](./command_disconnect.md)
- [TTL command reference](./command.md)
