# getpassword2

## Command name

- `getpassword2`

## Syntax

```text
getpassword2 <filename> <password name> <strvar> <encrypt string>
```

| Parameter | Description |
| --- | --- |
| `filename` | Password file. |
| `password name` | Name of the password. |
| `strvar` | String variable that receives the password. |
| `encrypt string` | Variable that contains the encryption key used in `setpassword2`. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'getpassword2' strExpression strExpression keyword p11Expression
```

## Description of this command

- Gets a password from the password file.
- `result` is set to 1 on success.
- If the password does not exist or the key is wrong, `result` is set to 0 and `strvar` is not changed.

### Differences between Windows and WSL

- On Windows, the path is used with `\` separators. On WSL, `\` is converted to `/`, and a path with a drive letter such as `c:\work` is converted to `/mnt/c/work`.

## Input examples

```text
getpassword2 'password.dat' 'mypassword' pass key
```

## Remarks

- The encryption key must be given as a variable. A string literal is a syntax error.
- Unlike Tera Term, a dialog is not displayed when the password does not exist.
- The password file is not compatible with Tera Term. It is a JSON file, and passwords are encrypted with `cryptography.fernet.Fernet`.
- On WSL, write the drive letter in lowercase. `C:\work` is converted to `/mnt/C/work`, which normally does not exist.

## Example

```text
pass = 'secret'
key = 'my key'
setpassword2 'sample.dat' 'user1' pass key
getpassword2 'sample.dat' 'user1' value key  ; => result = 1, value = 'secret'
key = 'wrong key'
getpassword2 'sample.dat' 'user1' value key  ; => result = 0
filedelete 'sample.dat'
```

## See also

- [setpassword2](./command_setpassword2.md)
- [ispassword2](./command_ispassword2.md)
- [getpassword](./command_getpassword.md)
- [TTL command reference](./command.md)
