# regexoption

## Command name

- `regexoption`

## Syntax

```text
regexoption <option> [<option> ...]
```

| Parameter | Description |
| --- | --- |
| `option` | Option of regular expressions. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'regexoption' strExpression+
```

## Description of this command

- **This command is not supported.** An error occurs and the macro stops.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
regexoption 'OPTION_IGNORECASE'
```

## Remarks

- Regular expressions use the syntax of the Python `re` module. Options can be written in the pattern, such as `(?i)abc`.
- The grammar accepts this command, so `pyttl --check` does not report it.

## Example

```text
; This command stops the macro with an error.
regexoption 'OPTION_IGNORECASE'
```

## See also

- [strmatch](./command_strmatch.md)
- [strreplace](./command_strreplace.md)
- [TTL command reference](./command.md)
