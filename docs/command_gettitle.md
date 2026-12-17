# gettitle

## Command name

- `gettitle`

## Syntax

```text
gettitle <strvar>
```

| Parameter | Description |
| --- | --- |
| `strvar` | String variable that receives the title. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'gettitle' keyword
```

## Description of this command

- Gets the title of the window.
- With `pyttl` and Ansible there is no window. The value set by `settitle` is returned, or `dummy` if it has not been set.
- With the GUI, the title of the main window is returned.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
gettitle title
```

## Remarks

- None.

## Example

```text
settitle 'my title'
gettitle title  ; => title = 'my title'
```

## See also

- [settitle](./command_settitle.md)
- [TTL command reference](./command.md)
