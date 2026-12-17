# setexitcode

## Command name

- `setexitcode`

## Syntax

```text
setexitcode <code>
```

| Parameter | Description |
| --- | --- |
| `code` | Integer. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'setexitcode' p11Expression
```

## Description of this command

- Sets the value of `result` at the end of the macro.
- When the macro ends, `result` is overwritten with `code`. `result` does not change at the time this command is executed.

### Differences between Windows and WSL

- There is no difference.

## Input examples

```text
setexitcode 1
```

## Remarks

- With `pyttl --result`, a macro that ends with `result` = 0 is treated as an error. Therefore, `setexitcode 0` means failure.
- Unlike Tera Term, it is not the exit code of the process.

## Example

```text
result = 1
setexitcode 3  ; => result = 1
; When the macro ends, result becomes 3.
```

## See also

- [end](./syntax.md#endexit)
- [TTL command reference](./command.md)
