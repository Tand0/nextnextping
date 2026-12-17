# delpassword2

## Command name

- `delpassword2`

## Syntax

```text
delpassword2 <filename> <password name>
```

| Parameter | Description |
| --- | --- |
| `filename` | Password file. |
| `password name` | Name of the password. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'delpassword2' strExpression strExpression
```

## Description of this command

- Deletes a password from the password file.
- `delpassword` and `delpassword2` do the same thing in this application.
- `result` is not changed, even if the password does not exist.

### Differences between Windows and WSL

- On Windows, the path is used with `\` separators. On WSL, `\` is converted to `/`, and a path with a drive letter such as `c:\work` is converted to `/mnt/c/work`.

## Input examples

```text
delpassword2 'password.dat' 'mypassword'
```

## Remarks

- If the password file does not exist, an empty password file is created.
- The password file is not compatible with Tera Term. It is a JSON file, and passwords are encrypted with `cryptography.fernet.Fernet`.
- On WSL, write the drive letter in lowercase. `C:\work` is converted to `/mnt/C/work`, which normally does not exist.

## Example

```text
pass = 'secret'
setpassword 'sample.dat' 'user1' pass
delpassword2 'sample.dat' 'user1'
ispassword 'sample.dat' 'user1'  ; => result = 0
filedelete 'sample.dat'
```

## See also

- [setpassword](./command_setpassword.md)
- [ispassword](./command_ispassword.md)
- [getpassword](./command_getpassword.md)
- [TTL command reference](./command.md)
