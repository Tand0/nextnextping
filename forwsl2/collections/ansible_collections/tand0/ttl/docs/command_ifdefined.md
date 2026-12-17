# ifdefined

## Command name

- `ifdefined`

## Syntax

```text
ifdefined <name>
```

| Parameter | Description |
| --- | --- |
| `name` | Name of a variable or a label. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'ifdefined' KEYWORD
```

## Description of this command

- Checks the type of a variable and sets `result`.

    | result | Meaning |
    | --- | --- |
    | 0 | Not defined |
    | 1 | Integer |
    | 3 | String |
    | 4 | Label |
    | 5 | Integer array |
    | 6 | String array |

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
ifdefined value
```

## Remarks

- None.

## Example

```text
ifdefined value  ; => result = 0
value = 1
ifdefined value  ; => result = 1
value = 'a'
ifdefined value  ; => result = 3
intdim array 3
ifdefined array  ; => result = 5
```

## See also

- [intdim](./command_intdim.md)
- [strdim](./command_strdim.md)
- [TTL command reference](./command.md)
