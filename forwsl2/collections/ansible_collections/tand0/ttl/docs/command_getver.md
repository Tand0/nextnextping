# getver

## Command name

- `getver`

## Syntax

```text
getver <strvar> [<version>]
```

| Parameter | Description |
| --- | --- |
| `strvar` | String variable that receives the version. |
| `version` | Version to compare, such as `'1.33'`. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'getver' keyword strExpression?
```

## Description of this command

- Gets the version of this application, such as `1.33`. It is not the version of Tera Term.
- If `version` is given, `result` is set to one of the following values.

    | result | Meaning |
    | --- | --- |
    | -1 | This application is older than `version` |
    | 0 | Same |
    | 1 | This application is newer than `version` |

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
getver ver
getver ver '1.33'
```

## Remarks

- Versions are compared as decimal numbers. For example, 1.4 is newer than 1.33.

## Example

```text
getver ver '1.1'  ; => result = 1
getver ver '999.9'  ; => result = -1
```

## See also

- [getttdir](./command_getttdir.md)
- [TTL command reference](./command.md)
