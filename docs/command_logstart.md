# logstart

## Command name

- `logstart`

## Syntax

```text
logstart
```

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'logstart'
```

## Description of this command

- Resumes the logging paused by `logpause`.
- It does not open a log file. Use `logopen` to start logging.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
logstart
```

## Remarks

- None.

## Example

```text
logopen 'sample.log' 0 0
logpause
dispstr 'hidden'
logstart
dispstr 'visible'
logclose
fileopen fh 'sample.log' 0
filereadln fh line  ; => line = 'visible'
fileclose fh
filedelete 'sample.log'
```

## See also

- [logpause](./command_logpause.md)
- [logopen](./command_logopen.md)
- [TTL command reference](./command.md)
