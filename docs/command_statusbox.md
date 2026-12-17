# statusbox

## Command name

- `statusbox`

## Syntax

```text
statusbox <message> <title> [<special>]
```

| Parameter | Description |
| --- | --- |
| `message` | Message. |
| `title` | Title. |
| `special` | Ignored. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'statusbox' strExpression strExpression p11Expression?
```

## Description of this command

- Writes the message to the display and the log. No dialog is displayed, even with the GUI.
- `result` is not changed.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
statusbox 'Connecting...' 'Status'
```

## Remarks

- None.

## Example

```text
result = 5
statusbox 'Connecting...' 'Status'  ; => result = 5
closesbox
```

## See also

- [closesbox](./command_closesbox.md)
- [bringupbox](./command_bringupbox.md)
- [messagebox](./command_messagebox.md)
- [TTL command reference](./command.md)
