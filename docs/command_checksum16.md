# checksum16, checksum16file

## Command name

- `checksum16`
- `checksum16file`

## Syntax

```text
checksum16 <intvar> <string>
checksum16file <intvar> <filename>
```

| Parameter | Description |
| --- | --- |
| `intvar` | Integer variable that receives the result. |
| `string` | String to calculate. |
| `filename` | File to calculate. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'checksum16' keyword strExpression
'checksum16file' keyword strExpression
```

## Description of this command

- Calculates a 16-bit checksum. It is the lower 16 bits of the sum of all bytes.
- `checksum16` calculates a string in UTF-8. `result` is not changed.
- `checksum16file` calculates the contents of a file. `result` is set to 0 on success. If the file cannot be read, `result` is set to -1 and `intvar` is set to 0.

### Differences between Windows and WSL

- `checksum16` is the same on both systems.
- For `checksum16file` on WSL, the path is NOT converted. Use a Linux path such as `/mnt/c/work/data.bin`. `c:\work\data.bin` and `work\data.bin` work on Windows only.

## Input examples

```text
checksum16 value 'abc'
checksum16file value 'data.bin'
```

## Remarks

- None.

## Example

```text
checksum16 value 'abc'  ; => value = 294
filecreate fh 'sample.txt'
filewrite fh 'abc'
fileclose fh
checksum16file value 'sample.txt'  ; => result = 0, value = 294
filedelete 'sample.txt'
checksum16file value 'sample.txt'  ; => result = -1, value = 0
```

## See also

- [checksum8, checksum8file](./command_checksum8.md)
- [checksum32, checksum32file](./command_checksum32.md)
- [crc16, crc16file](./command_crc16.md)
- [crc32, crc32file](./command_crc32.md)
- [TTL command reference](./command.md)
