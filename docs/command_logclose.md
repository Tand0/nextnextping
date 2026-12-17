# logclose

## Command name

- `logclose`

## Syntax

```text
logclose
```

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'logclose'
```

## Description of this command

- Stops logging and closes the log file.
- If no log is open, nothing happens. `result` is not changed.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
logclose
```

## Remarks

- The log is also closed automatically when the macro ends.

## Example

```text
logopen 'sample.log' 0 0
logwrite 'abc'#10
logclose
filedelete 'sample.log'  ; => result = 1
```

## See also

- [logopen](./command_logopen.md)
- [logwrite](./command_logwrite.md)
- [TTL command reference](./command.md)
