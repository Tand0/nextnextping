# passwordbox

## Command name

- `passwordbox`

## Syntax

```text
passwordbox <message> <title> [<special>]
```

| Parameter | Description |
| --- | --- |
| `message` | Message. |
| `title` | Title. |
| `special` | Ignored. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'passwordbox' strExpression strExpression p11Expression?
```

## Description of this command

- With the GUI (`nextnextping`), shows a dialog to enter a password. The input is set in `inputstr`. `result` is set to 1, or to 0 if the dialog is canceled or the input is empty.
- With `pyttl` and Ansible, no dialog is displayed. `inputstr` is always set to `aaa`, and `result` is not changed.

### Differences between Windows and WSL

- With `pyttl` and Ansible, there is no difference. The GUI shows the dialog on both systems. On WSL, an environment that can display windows, such as WSLg, is required.

## Input examples

```text
passwordbox 'Enter password' 'Login'
```

## Remarks

- For macros that run with `pyttl`, save the password in advance and use `getpassword`.

## Example

```text
; With pyttl
passwordbox 'Enter password' 'Login'  ; => inputstr = 'aaa'
```

## See also

- [inputbox](./command_inputbox.md)
- [setpassword](./command_setpassword.md)
- [getpassword](./command_getpassword.md)
- [TTL command reference](./command.md)
