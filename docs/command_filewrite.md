# filewrite

## Command name

- `filewrite`

## Syntax

```text
filewrite <file handle> <data>
```

| Parameter | Description |
| --- | --- |
| `file handle` | Variable used in `fileopen` or `filecreate`. |
| `data` | String or integer to write. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'filewrite' keyword (strExpression|p11Expression)*
```

## Description of this command

- Writes data to a file in UTF-8. No line break is added.
- An integer is written as a decimal string. For example, 65 is written as `65`.
- `result` is not changed.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
filewrite fh 'abc'
filewrite fh 123
```

## Remarks

- The grammar accepts two or more values, but only the first one is written. If no value is given, the macro stops with an error.
- Add `#13#10` to the string if you need a line break.
- Command Prompt reads batch files in CP932 on Japanese Windows. Non-ASCII characters in a batch file created by this command are garbled.

## Example

```text
filecreate fh 'sample.txt'
filewrite fh 'abc'
filewrite fh 65
fileclose fh
filestat 'sample.txt' size  ; => size = 5
filedelete 'sample.txt'
```

## See also

- [filewriteln](./command_filewriteln.md)
- [filecreate](./command_filecreate.md)
- [fileopen](./command_fileopen.md)
- [fileclose](./command_fileclose.md)
- [TTL command reference](./command.md)
