# mpause

## Command name

- `mpause`

## Syntax

```text
mpause <milliseconds>
```

| Parameter | Description |
| --- | --- |
| `milliseconds` | Time to wait. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'mpause' p11Expression
```

## Description of this command

- Pauses the macro for the specified time in milliseconds. `result` is not changed.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
mpause 500
```

## Remarks

- Data received during the pause is processed by the next command that receives data.

## Example

```text
result = 5
mpause 100  ; => result = 5
```

## See also

- [pause](./command_pause.md)
- [wait](./command_wait.md)
- [TTL command reference](./command.md)
