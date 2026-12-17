# execcmnd

## Command name

- `execcmnd`

## Syntax

```text
execcmnd <statement>
```

| Parameter | Description |
| --- | --- |
| `statement` | Macro statement. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'execcmnd' strExpression
```

## Description of this command

- Executes the string as a TTL statement.
- Variables are shared with the calling macro.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
execcmnd 'a = 1'
```

## Remarks

- Two or more lines can be executed if they are separated by `#10`.
- Labels in the string are not registered, so they cannot be used with `call`.
- If the string has a syntax error, an error occurs and the macro stops.

## Example

```text
execcmnd 'value = 2 * 3'  ; => value = 6
```

## See also

- [include](./syntax.md#include)
- [call](./syntax.md#call)
- [TTL command reference](./command.md)
