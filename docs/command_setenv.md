# setenv

## Command name

- `setenv`

## Syntax

```text
setenv <envname> <strvar>
```

| Parameter | Description |
| --- | --- |
| `envname` | Name of the environment variable. |
| `strvar` | Variable that contains the value. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'setenv' strExpression keyword
```

## Description of this command

- Sets an environment variable.
- It is valid only in this application and in the commands started by `exec` and `connect '/cmd'`.

### Differences between Windows and WSL

- Names are not case-sensitive on Windows. They are case-sensitive on WSL.

## Input examples

```text
setenv 'LANG' value
```

## Remarks

- The value must be given as a variable. A string literal is a syntax error.

## Example

```text
value = 'abc'
setenv 'SAMPLE_ENV' value
getenv 'SAMPLE_ENV' s  ; => s = 'abc'
```

## See also

- [getenv](./command_getenv.md)
- [expandenv](./command_expandenv.md)
- [exec](./command_exec.md)
- [TTL command reference](./command.md)
