# intdim

## Command name

- `intdim`

## Syntax

```text
intdim <array name> <size>
```

| Parameter | Description |
| --- | --- |
| `array name` | Name of the array. |
| `size` | Number of elements. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'intdim' KEYWORD p11Expression
```

## Description of this command

- Creates an integer array. The index starts from 0 and ends at `size` - 1.
- All elements are initialized to 0.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
intdim array 10
```

## Remarks

- If an element that does not exist is read, an error occurs and the macro stops.
- A value can be assigned to an element beyond the size. The size is not checked.

## Example

```text
intdim array 3
value = array[2]  ; => value = 0
array[2] = 5
value = array[2]  ; => value = 5
```

## See also

- [strdim](./command_strdim.md)
- [ifdefined](./command_ifdefined.md)
- [TTL command reference](./command.md)
