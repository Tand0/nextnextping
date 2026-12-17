# getipv6addr

## Command name

- `getipv6addr`

## Syntax

```text
getipv6addr <string array> <intvar>
```

| Parameter | Description |
| --- | --- |
| `string array` | String array that receives the addresses. |
| `intvar` | Integer variable that receives the number of addresses. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'getipv6addr' keyword keyword
```

## Description of this command

- Gets the IPv6 addresses of the PC that runs the macro. They are set in the elements from 0.
- `result` is set to 1 if there is at least one address.

### Differences between Windows and WSL

- The addresses and their number depend on the name resolution of each system.

## Input examples

```text
getipv6addr addr num
```

## Remarks

- The array does not have to be declared with `strdim`.
- If the PC has no IPv6 address, the name may not be resolved. In that case, an error occurs and the macro stops.

## Example

```text
; Requires an IPv6 address.
getipv6addr addr num
for i 0 (num - 1)
    dispstr addr[i] #13#10
next
```

## See also

- [getipv4addr](./command_getipv4addr.md)
- [gethostname](./command_gethostname.md)
- [TTL command reference](./command.md)
