# strdim

## Command name

- `strdim`

## Syntax

```text
strdim <array name> <size>
```

| Parameter | Description |
| --- | --- |
| `array name` | Name of the array. |
| `size` | Number of elements. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'strdim' KEYWORD p11Expression
```

## Description of this command

- Creates a string array. The index starts from 0 and ends at `size` - 1.
- All elements are initialized to an empty string.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
strdim array 10
```

## Remarks

- If an element that does not exist is read, an error occurs and the macro stops.
- A value can be assigned to an element beyond the size. The size is not checked.

## Example

```text
strdim array 3
value = array[2]  ; => value = ''
array[2] = 'abc'
value = array[2]  ; => value = 'abc'
```

## See also

- [intdim](./command_intdim.md)
- [ifdefined](./command_ifdefined.md)
- [TTL command reference](./command.md)
