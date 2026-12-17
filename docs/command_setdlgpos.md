# setdlgpos

## Command name

- `setdlgpos`

## Syntax

```text
setdlgpos [<value> ...]
```

| Parameter | Description |
| --- | --- |
| `value` | Ignored. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'setdlgpos' p11Expression*
```

## Description of this command

- This command is accepted for compatibility with Tera Term macros, but it does nothing.
- The command is written to the display and the log.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
setdlgpos 100 100
```

## Remarks

- None.

## Example

```text
result = 5
setdlgpos 100 100  ; => result = 5
```

## See also

- [messagebox](./command_messagebox.md)
- [statusbox](./command_statusbox.md)
- [TTL command reference](./command.md)
