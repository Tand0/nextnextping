# logpause

## Command name

- `logpause`

## Syntax

```text
logpause
```

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'logpause'
```

## Description of this command

- Pauses logging. Received data and the output of `dispstr` are not written to the log until `logstart` is executed.
- The output of `logwrite` is written even while logging is paused.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
logpause
```

## Remarks

- `logopen` and `logclose` cancel the pause.

## Example

```text
logopen 'sample.log' 0 0
logpause
dispstr 'hidden'
logwrite 'visible'
logclose
fileopen fh 'sample.log' 0
filereadln fh line  ; => line = 'visible'
fileclose fh
filedelete 'sample.log'
```

## See also

- [logstart](./command_logstart.md)
- [logopen](./command_logopen.md)
- [logwrite](./command_logwrite.md)
- [TTL command reference](./command.md)
