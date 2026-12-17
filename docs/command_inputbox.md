# inputbox

## Command name

- `inputbox`

## Syntax

```text
inputbox <message> <title> [<default>] [<special>]
```

| Parameter | Description |
| --- | --- |
| `message` | Message. |
| `title` | Title. |
| `default` | Ignored. |
| `special` | Ignored. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'inputbox' strExpression strExpression strExpression? p11Expression?
```

## Description of this command

- With the GUI (`nextnextping`), shows a dialog to enter a string. The input is set in `inputstr`. `result` is set to 1, or to 0 if the dialog is canceled or the input is empty.
- With `pyttl` and Ansible, no dialog is displayed. `inputstr` is always set to `aaa`, and `result` is not changed.

### Differences between Windows and WSL

- With `pyttl` and Ansible, there is no difference. The GUI shows the dialog on both systems. On WSL, an environment that can display windows, such as WSLg, is required.

## Input examples

```text
inputbox 'Enter host name' 'Login'
```

## Remarks

- For macros that run with `pyttl`, give values as command line parameters and use `param2` and later.

## Example

```text
; With pyttl
inputbox 'Enter host name' 'Login'  ; => inputstr = 'aaa'
```

## See also

- [passwordbox](./command_passwordbox.md)
- [messagebox](./command_messagebox.md)
- [TTL command reference](./command.md)
