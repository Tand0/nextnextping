# logwrite

## Command name

- `logwrite`

## Syntax

```text
logwrite <string>
```

| Parameter | Description |
| --- | --- |
| `string` | String to write. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'logwrite' strExpression
```

## Description of this command

- Writes a string to the log file in UTF-8. Nothing is displayed or sent.
- If no log is open, nothing happens.
- No line break is added. Add `#13#10` or `#10` if you need one.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
logwrite 'Log start'#13#10
```

## Remarks

- Line breaks are written as they are. They are not converted to the line break of the OS.

## Example

```text
logopen 'sample.log' 0 0
logwrite 'abc'
logwrite 'def'#10
logclose
fileopen fh 'sample.log' 0
filereadln fh line  ; => line = 'abcdef'
fileclose fh
filedelete 'sample.log'
```

## See also

- [logopen](./command_logopen.md)
- [dispstr](./command_dispstr.md)
- [TTL command reference](./command.md)
