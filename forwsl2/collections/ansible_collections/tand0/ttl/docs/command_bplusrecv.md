# bplusrecv

## Command name

- `bplusrecv`

## Syntax

```text
bplusrecv
```

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'bplusrecv'
```

## Description of this command

- Does nothing except write the command name to the display and the log.
- No file is received. The B-Plus protocol is not implemented.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
bplusrecv
```

## Remarks

- Use `scprecv` to receive a file.

## Example

```text
result = 5
bplusrecv  ; => result = 5
```

## See also

- [scprecv](./command_scprecv.md)
- [TTL command reference](./command.md)
