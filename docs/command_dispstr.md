# dispstr

## Command name

- `dispstr`

## Syntax

```text
dispstr <string> [<string> ...]
```

| Parameter | Description |
| --- | --- |
| `string` | String to display. Strings are displayed in order without separators. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'dispstr' strExpression+
```

## Description of this command

- Displays strings on the standard output (or on the result screen of the GUI) and writes them to the log.
- Nothing is sent to the server.
- If a variable contains an integer, the character with that code (lower 8 bits) is displayed.

### Differences between Windows and WSL

- CR, LF and CR+LF are converted to the line break of the OS: CR+LF on Windows, LF on WSL.

## Input examples

```text
dispstr 'Hello'#13#10
dispstr 'name=' name
```

## Remarks

- Integer literals such as `dispstr 65` are a syntax error. Use `#65`.

## Example

```text
name = 'world'
dispstr 'Hello ' name #13#10
```

## See also

- [logwrite](./command_logwrite.md)
- [send](./command_send.md)
- [TTL command reference](./command.md)
