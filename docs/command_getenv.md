# getenv

## Command name

- `getenv`

## Syntax

```text
getenv <envname> <strvar>
```

| Parameter | Description |
| --- | --- |
| `envname` | Name of the environment variable. |
| `strvar` | String variable that receives the value. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'getenv' strExpression keyword
```

## Description of this command

- Gets the value of an environment variable. If it does not exist, an empty string is set.

### Differences between Windows and WSL

- Names are not case-sensitive on Windows. They are case-sensitive on WSL.
- The variables that exist are also different. For example, the home folder is normally `USERPROFILE` on Windows and `HOME` on WSL.

## Input examples

```text
getenv 'PATH' path
```

## Remarks

- None.

## Example

```text
value = 'abc'
setenv 'SAMPLE_ENV' value
getenv 'SAMPLE_ENV' s  ; => s = 'abc'
getenv 'SAMPLE_NONE' s  ; => s = ''
```

## See also

- [setenv](./command_setenv.md)
- [expandenv](./command_expandenv.md)
- [TTL command reference](./command.md)
