# getipv4addr

## Command name

- `getipv4addr`

## Syntax

```text
getipv4addr <string array> <intvar>
```

| Parameter | Description |
| --- | --- |
| `string array` | String array that receives the addresses. |
| `intvar` | Integer variable that receives the number of addresses. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'getipv4addr' keyword keyword
```

## Description of this command

- Gets the IPv4 address of the PC that runs the macro.
- Only one address is returned, even if the PC has more than one. It is set in element 0, and `intvar` is set to 1.
- `result` is not changed.

### Differences between Windows and WSL

- On WSL, the address is often a loopback address such as `127.0.1.1`, because the host name is resolved by `/etc/hosts`.

## Input examples

```text
getipv4addr addr num
```

## Remarks

- The array does not have to be declared with `strdim`.
- If the host name cannot be resolved, an error occurs and the macro stops.

## Example

```text
getipv4addr addr num  ; => num = 1
dispstr addr[0] #13#10
```

## See also

- [getipv6addr](./command_getipv6addr.md)
- [gethostname](./command_gethostname.md)
- [TTL command reference](./command.md)
