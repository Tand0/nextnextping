# findfirst, findnext, findclose

## Command name

- `findfirst`
- `findnext`
- `findclose`

## Syntax

```text
findfirst <dir handle> <file name> <strvar>
findnext <dir handle> <strvar>
findclose <dir handle>
```

| Parameter | Description |
| --- | --- |
| `dir handle` | Variable name that identifies the search. |
| `file name` | Name to search for. `*` (any string) and `?` (any character) can be used. A folder can be added, such as `logs\*.txt`. |
| `strvar` | String variable that receives the name. The folder is not included. |

Grammar ([how to read](./command.md#how-to-read-the-syntax)):

```text
'findfirst' keyword strExpression keyword
'findnext' keyword keyword
'findclose' keyword
```

## Description of this command

- `findfirst` starts a search and gets the first name. `findnext` gets the next name. `findclose` ends the search.
- The results of `findfirst` and `findnext` are as follows. `result` is set to one of the following values.

    | result | Meaning |
    | --- | --- |
    | 1 | Found |
    | 0 | Not found. `strvar` becomes an empty string. |

- Names are returned in alphabetical order. Folders, `.` and `..` are also returned if they match. `*.*` matches all names.

### Differences between Windows and WSL

- Names are not case-sensitive on Windows. They are case-sensitive on WSL, even under `/mnt/c`, so `*.TXT` does not match `a.txt`.
- On Windows, the path is used with `\` separators. On WSL, `\` is converted to `/`, and a path with a drive letter such as `c:\work` is converted to `/mnt/c/work`.

## Input examples

```text
findfirst dh '*.ttl' name
findnext dh name
findclose dh
```

## Remarks

- Unlike Tera Term, `*.txt` does not match `a.txt2` on Windows.
- On WSL, write the drive letter in lowercase. `C:\work` is converted to `/mnt/C/work`, which normally does not exist.

## Example

```text
foldercreate 'work'
filecreate fh 'work/a.txt'
filewrite fh 'abc'
fileclose fh
filecreate fh 'work/b.txt'
filewrite fh 'abc'
fileclose fh
count = 0
findfirst dh 'work/*.txt' name  ; => result = 1, name = 'a.txt'
while result <> 0
    count = count + 1
    findnext dh name
endwhile
findclose dh
total = count  ; => total = 2
filedelete 'work/a.txt'
filedelete 'work/b.txt'
folderdelete 'work'
```

## See also

- [filesearch](./command_filesearch.md)
- [foldersearch](./command_foldersearch.md)
- [TTL command reference](./command.md)
