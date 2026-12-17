# filenamebox

## Command name

- `filenamebox`

## Syntax

```text
filenamebox <title> [<dialogtype>] [<initdir>]
```

| Parameter | Description |
| --- | --- |
| `title` | Title. |
| `dialogtype` | Ignored. |
| `initdir` | Ignored. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'filenamebox' strExpression p11Expression? strExpression?
```

## Description of this command

- With the GUI (`nextnextping`), shows a dialog to select a file to open. The path is set in `inputstr`, and `result` is set to 1. If the dialog is canceled, `result` is set to 0.
- With `pyttl` and Ansible, no dialog is displayed. `result` is always set to 0, and `inputstr` is set to `tmp.txt`.

### Differences between Windows and WSL

- With `pyttl` and Ansible, there is no difference. The GUI shows the dialog on both systems. On WSL, an environment that can display windows, such as WSLg, is required.

## Input examples

```text
filenamebox 'Select a file'
```

## Remarks

- None.

## Example

```text
; With pyttl
filenamebox 'Select a file'  ; => result = 0, inputstr = 'tmp.txt'
```

## See also

- [dirnamebox](./command_dirnamebox.md)
- [fileopen](./command_fileopen.md)
- [TTL command reference](./command.md)
