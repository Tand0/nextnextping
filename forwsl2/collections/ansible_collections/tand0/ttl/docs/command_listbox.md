# listbox

## Command name

- `listbox`

## Syntax

```text
listbox <message> <title> <string array> [<selected>] [<option> ...]
```

| Parameter | Description |
| --- | --- |
| `message` | Message. |
| `title` | Title. |
| `string array` | String array that contains the items. |
| `selected` | Index of the item selected first. The default is 0. |
| `option` | Ignored. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'listbox' strExpression strExpression keyword p11Expression? strExpression*
```

## Description of this command

- With the GUI (`nextnextping`), shows a dialog to select an item. `result` is set to the index of the item, starting from 0, or to -1 if the dialog is canceled.
- With `pyttl` and Ansible, no dialog is displayed. `result` is always set to -1 (canceled).

### Differences between Windows and WSL

- With `pyttl` and Ansible, there is no difference. The GUI shows the dialog on both systems. On WSL, an environment that can display windows, such as WSLg, is required.

## Input examples

```text
listbox 'Select a host' 'Host' hosts
```

## Remarks

- None.

## Example

```text
; With pyttl
strdim hosts 2
hosts[0] = 'router1'
hosts[1] = 'router2'
listbox 'Select a host' 'Host' hosts  ; => result = -1
```

## See also

- [strdim](./command_strdim.md)
- [yesnobox](./command_yesnobox.md)
- [TTL command reference](./command.md)
