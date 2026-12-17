# ispassword2

## Command name

- `ispassword2`

## Syntax

```text
ispassword2 <filename> <password name>
```

| Parameter | Description |
| --- | --- |
| `filename` | Password file. |
| `password name` | Name of the password. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'ispassword2' strExpression strExpression
```

## Description of this command

- Checks whether a password exists in the password file.
- `result` is set to one of the following values.

    | result | Meaning |
    | --- | --- |
    | 1 | Exists |
    | 0 | Does not exist |

- `ispassword` and `ispassword2` do the same thing in this application. The encryption key is not checked.

### Differences between Windows and WSL

- On Windows, the path is used with `\` separators. On WSL, `\` is converted to `/`, and a path with a drive letter such as `c:\work` is converted to `/mnt/c/work`.

## Input examples

```text
ispassword2 'password.dat' 'mypassword'
```

## Remarks

- The password file is not compatible with Tera Term. It is a JSON file, and passwords are encrypted with `cryptography.fernet.Fernet`.
- On WSL, write the drive letter in lowercase. `C:\work` is converted to `/mnt/C/work`, which normally does not exist.

## Example

```text
ispassword2 'sample.dat' 'user1'  ; => result = 0
pass = 'secret'
setpassword 'sample.dat' 'user1' pass
ispassword2 'sample.dat' 'user1'  ; => result = 1
filedelete 'sample.dat'
```

## See also

- [setpassword](./command_setpassword.md)
- [getpassword](./command_getpassword.md)
- [delpassword](./command_delpassword.md)
- [TTL command reference](./command.md)
