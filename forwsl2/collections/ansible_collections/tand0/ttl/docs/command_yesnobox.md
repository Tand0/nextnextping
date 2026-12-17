# yesnobox

## Command name

- `yesnobox`

## Syntax

```text
yesnobox <message> <title> [<special>]
```

| Parameter | Description |
| --- | --- |
| `message` | Message. |
| `title` | Title. |
| `special` | Ignored. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'yesnobox' strExpression strExpression p11Expression?
```

## Description of this command

- With the GUI (`nextnextping`), shows a dialog with Yes and No. `result` is set to 1 for Yes and to 0 for No.
- With `pyttl` and Ansible, no dialog is displayed. `result` is always set to 1 (Yes).

### Differences between Windows and WSL

- With `pyttl` and Ansible, there is no difference. The GUI shows the dialog on both systems. On WSL, an environment that can display windows, such as WSLg, is required.

## Input examples

```text
yesnobox 'Continue?' 'Confirm'
```

## Remarks

- Do not use this command as the only check before a dangerous operation, because `pyttl` always answers Yes.

## Example

```text
; With pyttl
yesnobox 'Continue?' 'Confirm'  ; => result = 1
```

## See also

- [messagebox](./command_messagebox.md)
- [listbox](./command_listbox.md)
- [TTL command reference](./command.md)
