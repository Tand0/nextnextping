# setpassword2

## Command name

- `setpassword2`

## Syntax

```text
setpassword2 <filename> <password name> <strvar> <encrypt string>
```

| Parameter | Description |
| --- | --- |
| `filename` | Password file. If it does not exist, it is created. |
| `password name` | Name of the password. |
| `strvar` | Variable that contains the password. |
| `encrypt string` | Encryption key. Only the first 32 bytes are used as the key. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'setpassword2' strExpression strExpression keyword strExpression
```

## Description of this command

- Encrypts a password and saves it in the password file. If the name exists, the password is overwritten.
- `result` is set to one of the following values.

    | result | Meaning |
    | --- | --- |
    | 1 | Success |
    | 0 | The file could not be written |

### Differences between Windows and WSL

- On Windows, the path is used with `\` separators. On WSL, `\` is converted to `/`, and a path with a drive letter such as `c:\work` is converted to `/mnt/c/work`.

## Input examples

```text
setpassword2 'password.dat' 'mypassword' pass 'my key'
```

## Remarks

- The password must be given as a variable. A string literal is a syntax error.
- The password file is not compatible with Tera Term. It is a JSON file, and passwords are encrypted with `cryptography.fernet.Fernet`.
- On WSL, write the drive letter in lowercase. `C:\work` is converted to `/mnt/C/work`, which normally does not exist.

## Example

```text
pass = 'secret'
setpassword2 'sample.dat' 'user1' pass 'my key'  ; => result = 1
key = 'my key'
getpassword2 'sample.dat' 'user1' value key  ; => value = 'secret'
filedelete 'sample.dat'
```

## See also

- [getpassword2](./command_getpassword2.md)
- [ispassword2](./command_ispassword2.md)
- [setpassword](./command_setpassword.md)
- [TTL command reference](./command.md)
