# tolower

## Command name

- `tolower`

## Syntax

```text
tolower <strvar> <string>
```

| Parameter | Description |
| --- | --- |
| `strvar` | String variable that receives the result. |
| `string` | String to convert. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'tolower' keyword strExpression
```

## Description of this command

- Converts a string to lowercase.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
tolower s 'Abc'
```

## Remarks

- Letters other than A to Z, such as accented letters, are also converted.

## Example

```text
tolower s 'Abc 123'  ; => s = 'abc 123'
```

## See also

- [toupper](./command_toupper.md)
- [strcompare](./command_strcompare.md)
- [TTL command reference](./command.md)
