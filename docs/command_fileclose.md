# fileclose

## Command name

- `fileclose`

## Syntax

```text
fileclose <file handle>
```

| Parameter | Description |
| --- | --- |
| `file handle` | Variable used in `fileopen` or `filecreate`. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'fileclose' keyword
```

## Description of this command

- Closes a file. If the file is not open, nothing happens.
- `result` is not changed.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
fileclose fh
```

## Remarks

- Files are also closed automatically when the macro ends.
- Written data may not be saved to the file until it is closed.

## Example

```text
filecreate fh 'sample.txt'
filewrite fh 'abc'
fileclose fh
filedelete 'sample.txt'  ; => result = 1
```

## See also

- [fileopen](./command_fileopen.md)
- [filecreate](./command_filecreate.md)
- [TTL command reference](./command.md)
