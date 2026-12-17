# dirnamebox

## Command name

- `dirnamebox`

## Syntax

```text
dirnamebox <title> [<special>]
```

| Parameter | Description |
| --- | --- |
| `title` | Title. |
| `special` | Ignored. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'dirnamebox' strExpression p11Expression?
```

## Description of this command

- With the GUI (`nextnextping`), shows a dialog to select a folder. The path is set in `inputstr`, and `result` is set to 1. If the dialog is canceled, `result` is set to 0.
- With `pyttl` and Ansible, no dialog is displayed. `result` is always set to 1, and `inputstr` is set to the current folder.

### Differences between Windows and WSL

- With `pyttl` and Ansible, there is no difference. The GUI shows the dialog on both systems. On WSL, an environment that can display windows, such as WSLg, is required.

## Input examples

```text
dirnamebox 'Select a folder'
```

## Remarks

- None.

## Example

```text
; With pyttl
dirnamebox 'Select a folder'  ; => result = 1
```

## See also

- [filenamebox](./command_filenamebox.md)
- [getdir](./command_getdir.md)
- [TTL command reference](./command.md)
