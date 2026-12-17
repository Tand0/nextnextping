# filewriteln

## Command name

- `filewriteln`

## Syntax

```text
filewriteln <file handle> <data>
```

| Parameter | Description |
| --- | --- |
| `file handle` | Variable used in `fileopen` or `filecreate`. |
| `data` | String or integer to write. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'filewriteln' keyword (strExpression|p11Expression)*
```

## Description of this command

- Writes data to a file in UTF-8. A line break (LF) is added.
- An integer is written as a decimal string. For example, 65 is written as `65`.
- `result` is not changed.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
filewriteln fh 'abc'
filewriteln fh 123
```

## Remarks

- The grammar accepts two or more values, but only the first one is written. If no value is given, the macro stops with an error.
- The line break is LF on both systems. It is not converted to CR+LF on Windows.
- Command Prompt reads batch files in CP932 on Japanese Windows. Non-ASCII characters in a batch file created by this command are garbled.

## Example

```text
filecreate fh 'sample.txt'
filewriteln fh 'abc'
filewriteln fh 65
fileclose fh
filestat 'sample.txt' size  ; => size = 7
filedelete 'sample.txt'
```

## See also

- [filewrite](./command_filewrite.md)
- [filecreate](./command_filecreate.md)
- [fileopen](./command_fileopen.md)
- [fileclose](./command_fileclose.md)
- [TTL command reference](./command.md)
