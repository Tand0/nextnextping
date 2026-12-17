# crc16, crc16file

## Command name

- `crc16`
- `crc16file`

## Syntax

```text
crc16 <intvar> <string>
crc16file <intvar> <filename>
```

| Parameter | Description |
| --- | --- |
| `intvar` | Integer variable that receives the result. |
| `string` | String to calculate. |
| `filename` | File to calculate. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'crc16' keyword strExpression
'crc16file' keyword strExpression
```

## Description of this command

- Calculates a 16-bit CRC (CRC-16/IBM-SDLC).
- `crc16` calculates a string in UTF-8. `result` is not changed.
- `crc16file` calculates the contents of a file. `result` is set to 0 on success. If the file cannot be read, `result` is set to -1 and `intvar` is set to 0.

### Differences between Windows and WSL

- `crc16` is the same on both systems.
- For `crc16file` on WSL, the path is NOT converted. Use a Linux path such as `/mnt/c/work/data.bin`. `c:\work\data.bin` and `work\data.bin` work on Windows only.

## Input examples

```text
crc16 value 'abc'
crc16file value 'data.bin'
```

## Remarks

- None.

## Example

```text
crc16 value 'abc'  ; => value = 40485
filecreate fh 'sample.txt'
filewrite fh 'abc'
fileclose fh
crc16file value 'sample.txt'  ; => result = 0, value = 40485
filedelete 'sample.txt'
crc16file value 'sample.txt'  ; => result = -1, value = 0
```

## See also

- [crc32, crc32file](./command_crc32.md)
- [checksum8, checksum8file](./command_checksum8.md)
- [checksum16, checksum16file](./command_checksum16.md)
- [checksum32, checksum32file](./command_checksum32.md)
- [TTL command reference](./command.md)
