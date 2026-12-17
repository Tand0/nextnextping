# getpassword

## Command name

- `getpassword`

## Syntax

```text
getpassword <filename> <password name> <strvar>
```

| Parameter | Description |
| --- | --- |
| `filename` | Password file. |
| `password name` | Name of the password. |
| `strvar` | String variable that receives the password. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'getpassword' strExpression strExpression keyword
```

## Description of this command

- Gets a password from the password file.
- `result` is set to 1 on success.
- If the password does not exist, `result` is set to 0 and `strvar` is not changed.

### Differences between Windows and WSL

- On Windows, the path is used with `\` separators. On WSL, `\` is converted to `/`, and a path with a drive letter such as `c:\work` is converted to `/mnt/c/work`.

## Input examples

```text
getpassword 'password.dat' 'mypassword' pass
```

## Remarks

- Unlike Tera Term, a dialog is not displayed when the password does not exist. Use `passwordbox` and `setpassword`.
- The password file is not compatible with Tera Term. It is a JSON file, and passwords are encrypted with `cryptography.fernet.Fernet`.
- The encryption key of `setpassword` is fixed in the program. Anyone who can read the file can get the password. Use `setpassword2` if you need your own key, and protect the file.
- On WSL, write the drive letter in lowercase. `C:\work` is converted to `/mnt/C/work`, which normally does not exist.

## Example

```text
pass = 'secret'
setpassword 'sample.dat' 'user1' pass
getpassword 'sample.dat' 'user1' value  ; => result = 1, value = 'secret'
getpassword 'sample.dat' 'user2' value  ; => result = 0
filedelete 'sample.dat'
```

## See also

- [setpassword](./command_setpassword.md)
- [ispassword](./command_ispassword.md)
- [passwordbox](./command_passwordbox.md)
- [TTL command reference](./command.md)
