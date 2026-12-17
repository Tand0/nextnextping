# crc32, crc32file

## Command name

- `crc32`
- `crc32file`

## Syntax

```text
crc32 <intvar> <string>
crc32file <intvar> <filename>
```

| Parameter | Description |
| --- | --- |
| `intvar` | Integer variable that receives the result. |
| `string` | String to calculate. |
| `filename` | File to calculate. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'crc32' keyword strExpression
'crc32file' keyword strExpression
```

## Description of this command

- Calculates a 32-bit CRC (CRC-32/ISO-HDLC).
- `crc32` calculates a string in UTF-8. `result` is not changed.
- `crc32file` calculates the contents of a file. `result` is set to 0 on success. If the file cannot be read, `result` is set to -1 and `intvar` is set to 0.

### Differences between Windows and WSL

- `crc32` is the same on both systems.
- For `crc32file` on WSL, the path is NOT converted. Use a Linux path such as `/mnt/c/work/data.bin`. `c:\work\data.bin` and `work\data.bin` work on Windows only.

## Input examples

```text
crc32 value 'abc'
crc32file value 'data.bin'
```

## Remarks

- None.

## Example

```text
crc32 value 'abc'  ; => value = 891568578
filecreate fh 'sample.txt'
filewrite fh 'abc'
fileclose fh
crc32file value 'sample.txt'  ; => result = 0, value = 891568578
filedelete 'sample.txt'
crc32file value 'sample.txt'  ; => result = -1, value = 0
```

## See also

- [crc16, crc16file](./command_crc16.md)
- [checksum8, checksum8file](./command_checksum8.md)
- [checksum16, checksum16file](./command_checksum16.md)
- [checksum32, checksum32file](./command_checksum32.md)
- [TTL command reference](./command.md)
