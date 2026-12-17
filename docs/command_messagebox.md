# messagebox

## Command name

- `messagebox`

## Syntax

```text
messagebox <message> <title> [<special>]
```

| Parameter | Description |
| --- | --- |
| `message` | Message. |
| `title` | Title. |
| `special` | Ignored. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'messagebox' strExpression strExpression p11Expression?
```

## Description of this command

- With the GUI (`nextnextping`), shows a message and waits until the dialog is closed. If `TTL ignore messagebox` is enabled in the settings, no dialog is displayed.
- With `pyttl` and Ansible, no dialog is displayed. The message is written to the display and the log, and the macro continues.
- `result` is not changed.

### Differences between Windows and WSL

- With `pyttl` and Ansible, there is no difference. The GUI shows the dialog on both systems. On WSL, an environment that can display windows, such as WSLg, is required.

## Input examples

```text
messagebox 'Finished' 'Info'
```

## Remarks

- None.

## Example

```text
result = 5
messagebox 'Finished' 'Info'  ; => result = 5
```

## See also

- [statusbox](./command_statusbox.md)
- [yesnobox](./command_yesnobox.md)
- [dispstr](./command_dispstr.md)
- [TTL command reference](./command.md)
