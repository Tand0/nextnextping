# toupper

## Command name

- `toupper`

## Syntax

```text
toupper <strvar> <string>
```

| Parameter | Description |
| --- | --- |
| `strvar` | String variable that receives the result. |
| `string` | String to convert. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'toupper' keyword strExpression
```

## Description of this command

- Converts a string to uppercase.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
toupper s 'Abc'
```

## Remarks

- Letters other than A to Z, such as accented letters, are also converted.

## Example

```text
toupper s 'Abc 123'  ; => s = 'ABC 123'
```

## See also

- [tolower](./command_tolower.md)
- [strcompare](./command_strcompare.md)
- [TTL command reference](./command.md)
