# show

## Command name

- `show`

## Syntax

```text
show <flag>
```

| Parameter | Description |
| --- | --- |
| `flag` | Ignored. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'show' p11Expression
```

## Description of this command

- This command is accepted for compatibility with Tera Term macros, but it does nothing.
- The command is written to the display and the log.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
show 0
```

## Remarks

- None.

## Example

```text
result = 5
show 0  ; => result = 5
```

## See also

- [setdlgpos](./command_setdlgpos.md)
- [TTL command reference](./command.md)
