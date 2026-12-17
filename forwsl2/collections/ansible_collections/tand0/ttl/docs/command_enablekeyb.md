# enablekeyb

## Command name

- `enablekeyb`

## Syntax

```text
enablekeyb <flag>
```

| Parameter | Description |
| --- | --- |
| `flag` | Ignored. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'enablekeyb' p11Expression
```

## Description of this command

- This command is accepted for compatibility with Tera Term macros, but it does nothing.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
enablekeyb 0
```

## Remarks

- None.

## Example

```text
result = 5
enablekeyb 0  ; => result = 5
```

## See also

- [show](./command_show.md)
- [setecho](./command_setecho.md)
- [TTL command reference](./command.md)
