# settitle

## Command name

- `settitle`

## Syntax

```text
settitle <title>
```

| Parameter | Description |
| --- | --- |
| `title` | New title. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'settitle' strExpression
```

## Description of this command

- Sets the title of the window.
- With the GUI, the title of the main window changes.
- With `pyttl` and Ansible there is no window. The value is only kept for `gettitle`.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
settitle 'Tokyo router'
```

## Remarks

- None.

## Example

```text
settitle 'Tokyo router'
gettitle title  ; => title = 'Tokyo router'
```

## See also

- [gettitle](./command_gettitle.md)
- [TTL command reference](./command.md)
