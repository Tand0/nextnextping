# filereadln

## Command name

- `filereadln`

## Syntax

```text
filereadln <file handle> <strvar>
```

| Parameter | Description |
| --- | --- |
| `file handle` | Variable used in `fileopen`. |
| `strvar` | String variable that receives the line. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'filereadln' keyword keyword
```

## Description of this command

- Reads one line from a file. The line break (LF or CR+LF) is removed.
- `result` is set to one of the following values.

    | result | Meaning |
    | --- | --- |
    | 0 | A line was read |
    | 1 | End of the file. `strvar` becomes an empty string. |

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
filereadln fh line
```

## Remarks

- The file is read as UTF-8. Characters in other encodings such as Shift_JIS are not read correctly.

## Example

```text
filecreate fh 'sample.txt'
filewriteln fh 'a'
filewriteln fh 'b'
fileclose fh
count = 0
fileopen fh 'sample.txt' 0
result = 0
while result = 0
    filereadln fh line
    if result = 0 then
        count = count + 1
    endif
endwhile
fileclose fh
total = count  ; => total = 2
filedelete 'sample.txt'
```

## See also

- [fileopen](./command_fileopen.md)
- [fileread](./command_fileread.md)
- [filewriteln](./command_filewriteln.md)
- [TTL command reference](./command.md)
