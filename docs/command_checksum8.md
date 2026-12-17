# checksum8, checksum8file

## Command name

- `checksum8`
- `checksum8file`

## Syntax

```text
checksum8 <intvar> <string>
checksum8file <intvar> <filename>
```

| Parameter | Description |
| --- | --- |
| `intvar` | Integer variable that receives the result. |
| `string` | String to calculate. |
| `filename` | File to calculate. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'checksum8' keyword strExpression
'checksum8file' keyword strExpression
```

## Description of this command

- Calculates an 8-bit checksum. It is the lower 8 bits of the sum of all bytes.
- `checksum8` calculates a string in UTF-8. `result` is not changed.
- `checksum8file` calculates the contents of a file. `result` is set to 0 on success. If the file cannot be read, `result` is set to -1 and `intvar` is set to 0.

### Differences between Windows and WSL

- `checksum8` is the same on both systems.
- For `checksum8file` on WSL, the path is NOT converted. Use a Linux path such as `/mnt/c/work/data.bin`. `c:\work\data.bin` and `work\data.bin` work on Windows only.

## Input examples

```text
checksum8 value 'abc'
checksum8file value 'data.bin'
```

## Remarks

- None.

## Example

```text
checksum8 value 'abc'  ; => value = 38
filecreate fh 'sample.txt'
filewrite fh 'abc'
fileclose fh
checksum8file value 'sample.txt'  ; => result = 0, value = 38
filedelete 'sample.txt'
checksum8file value 'sample.txt'  ; => result = -1, value = 0
```

## See also

- [checksum16, checksum16file](./command_checksum16.md)
- [checksum32, checksum32file](./command_checksum32.md)
- [crc16, crc16file](./command_crc16.md)
- [crc32, crc32file](./command_crc32.md)
- [TTL command reference](./command.md)
