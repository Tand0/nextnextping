# setpassword

## Command name

- `setpassword`

## Syntax

```text
setpassword <filename> <password name> <strvar>
```

| Parameter | Description |
| --- | --- |
| `filename` | Password file. If it does not exist, it is created. |
| `password name` | Name of the password. |
| `strvar` | Variable that contains the password. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'setpassword' strExpression strExpression keyword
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
setpassword 'password.dat' 'mypassword' pass
```

## Remarks

- The password must be given as a variable. A string literal is a syntax error.
- The password file is not compatible with Tera Term. It is a JSON file, and passwords are encrypted with `cryptography.fernet.Fernet`.
- The encryption key of `setpassword` is fixed in the program. Anyone who can read the file can get the password. Use `setpassword2` if you need your own key, and protect the file.
- On WSL, write the drive letter in lowercase. `C:\work` is converted to `/mnt/C/work`, which normally does not exist.

## Example

```text
passwordbox 'Enter password' 'Login'
pass = inputstr
setpassword 'sample.dat' 'user1' pass  ; => result = 1
filedelete 'sample.dat'
```

## See also

- [getpassword](./command_getpassword.md)
- [ispassword](./command_ispassword.md)
- [delpassword](./command_delpassword.md)
- [setpassword2](./command_setpassword2.md)
- [TTL command reference](./command.md)
