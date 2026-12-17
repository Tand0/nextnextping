# strjoin

## Command name

- `strjoin`

## Syntax

```text
strjoin <strvar> <separator> [<count>]
```

| Parameter | Description |
| --- | --- |
| `strvar` | String variable that receives the result. |
| `separator` | Separator. |
| `count` | Number of strings to join. The default is 9. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'strjoin' keyword strExpression p11Expression?
```

## Description of this command

- Joins the system variables `groupmatchstr1`, `groupmatchstr2`, ... with the separator.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
strjoin s ',' 3
```

## Remarks

- If `count` is omitted, empty strings are also joined. For example, the result becomes `a-b-c------`.
- If `groupmatchstrN` is not set, an error occurs and the macro stops. Execute `strsplit` first.

## Example

```text
s = 'a,b,c'
strsplit s ','
strjoin t '-' result  ; => t = 'a-b-c'
```

## See also

- [strsplit](./command_strsplit.md)
- [strmatch](./command_strmatch.md)
- [TTL command reference](./command.md)
