
# TTL command reference

Command index

- Communication commands
    - [bplusrecv](./command_bplusrecv.md)
    - [changedir](./command_changedir.md)
    - [closett](./command_closett.md)
    - [connect](./command_connect.md) // Supplementary information  [connect](#connect)
    - [disconnect](./command_disconnect.md)
    - [dispstr](./command_dispstr.md)
    - [enablekeyb](./command_enablekeyb.md)
    - [flushrecv](./command_flushrecv.md)
    - [gethostname](./command_gethostname.md)
    - [getmodemstatus](./command_getmodemstatus.md)
    - [gettitle](./command_gettitle.md)
    - [logclose](./command_logclose.md)
    - [loginfo](./command_loginfo.md) // Not supported
    - [logopen](./command_logopen.md) // Supplementary information  [logopen](#logopen)
    - [logpause](./command_logpause.md)
    - [logstart](./command_logstart.md)
    - [logwrite](./command_logwrite.md)
    - [recvln](./command_recvln.md)
    - [scprecv](./command_scprecv.md) // The contents are sftp
    - [scpsend](./command_scpsend.md) // The contents are sftp
    - [send](./command_send.md)
    - [sendbinary](./command_sendbinary.md)
    - [sendbreak](./command_sendbreak.md) // Send to `Ctrl-C`
    - [sendfile](./command_sendfile.md) // Not supported
    - [sendln](./command_sendln.md)
    - [sendtext](./command_sendtext.md)
    - [setbaud](./command_setbaud.md)
    - [setdtr](./command_setdtr.md)
    - [setecho](./command_setecho.md)
    - [setflowctrl](./command_setflowctrl.md)
    - [setrts](./command_setrts.md)
    - [setspeed](./command_setspeed.md)
    - [settitle](./command_settitle.md)
    - [testlink](./command_testlink.md)
    - [unlink](./command_unlink.md)
    - [wait](./command_wait.md)
    - [wait4all](./command_wait4all.md) // Same as wait
    - [waitln](./command_waitln.md)
    - [waitn](./command_waitn.md) // Not supported

- Control commands
    - [break](./syntax.md#break)
    - [call](./syntax.md#call)
    - [continue](./syntax.md#continue)
    - [do, loop](./syntax.md#do)
    - [end](./syntax.md#endexit)
    - [execcmnd](./command_execcmnd.md)
    - [exit](./syntax.md#endexit)
    - [for, next](./syntax.md#for)
    - goto // It's not implemented.  I hate GOTO statements. When I was little, my mother forced me to use GOTO in Error Handling in VBA, but now I'm have the right not to use GOTO statements.
    - [if, then, elseif, else, endif](./syntax.md#if)
    - [include](./syntax.md#include)
    - [mpause](./command_mpause.md)
    - [pause](./command_pause.md)
    - [return](./syntax.md#call)
    - [until, enduntil](./syntax.md#until)
    - [while, endwhile](./syntax.md#while)

- String operation commands
    - [code2str](./command_code2str.md)
    - [expandenv](./command_expandenv.md)
    - [int2str](./command_int2str.md)
    - [regexoption](./command_regexoption.md) // Not supported
    - [sprintf](./command_sprintf.md)
    - [sprintf2](./command_sprintf2.md)
    - [str2code](./command_str2code.md)
    - [str2int](./command_str2int.md)
    - [strcompare](./command_strcompare.md)
    - [strconcat](./command_strconcat.md)
    - [strcopy](./command_strcopy.md)
    - [strinsert](./command_strinsert.md)
    - [strjoin](./command_strjoin.md)
    - [strlen](./command_strlen.md)
    - [strmatch](./command_strmatch.md)
    - [strremove](./command_strremove.md)
    - [strreplace](./command_strreplace.md)
    - [strscan](./command_strscan.md)
    - [strspecial](./command_strspecial.md)
    - [strsplit](./command_strsplit.md)
    - [strtrim](./command_strtrim.md)
    - [tolower](./command_tolower.md)
    - [toupper](./command_toupper.md)

- File operation commands
    - [basename](./command_basename.md)
    - [dirname](./command_dirname.md)
    - [fileclose](./command_fileclose.md)
    - [fileconcat](./command_fileconcat.md)
    - [filecopy](./command_filecopy.md)
    - [filecreate](./command_filecreate.md)
    - [filedelete](./command_filedelete.md)
    - [fileopen](./command_fileopen.md)
    - [filereadln](./command_filereadln.md)
    - [fileread](./command_fileread.md)
    - [filerename](./command_filerename.md)
    - [filesearch](./command_filesearch.md)
    - [filestat](./command_filestat.md)
    - [filetruncate](./command_filetruncate.md)
    - [filewrite](./command_filewrite.md)
    - [filewriteln](./command_filewriteln.md)
    - [findfirst, findnext, findclose](./command_findoperations.md)
    - [foldercreate](./command_foldercreate.md)
    - [folderdelete](./command_folderdelete.md)
    - [foldersearch](./command_foldersearch.md)
    - [getdir](./command_getdir.md)
    - [makepath](./command_makepath.md)
    - [setdir](./command_setdir.md)

- Password commands
    - [delpassword](./command_delpassword.md)
    - [delpassword2](./command_delpassword2.md) // Supplementary information [password](#password)
    - [getpassword](./command_getpassword.md)
    - [getpassword2](./command_getpassword2.md) // Supplementary information [password](#password)
    - [ispassword](./command_ispassword.md)
    - [ispassword2](./command_ispassword2.md)
    - [passwordbox](./command_passwordbox.md) // Limited
    - [setpassword](./command_setpassword.md)
    - [setpassword2](./command_setpassword2.md) // Supplementary information [password](#password)

- Miscellaneous commands
    - [assert](#assert) // Original commands
    - [bringupbox](./command_bringupbox.md)  // Limited
    - [checksum8](./command_checksum8.md)
    - [checksum8file](./command_checksum8.md)
    - [checksum16](./command_checksum16.md)
    - [checksum16file](./command_checksum16.md)
    - [checksum32](./command_checksum32.md)
    - [checksum32file](./command_checksum32.md)
    - [closesbox](./command_closesbox.md)  // Limited
    - [crc16](./command_crc16.md)  // CRC-16/IBM-SDLC
    - [crc16file](./command_crc16.md) // CRC-16/IBM-SDLC
    - [crc32](./command_crc32.md)  // CRC-32/ISO-HDLC
    - [crc32file](./command_crc32.md)  // CRC-32/ISO-HDLC
    - [exec](./command_exec.md)
    - [dirnamebox](./command_dirnamebox.md)  // Limited
    - [filenamebox](./command_filenamebox.md)  // Limited
    - [getdate](./command_getdate.md)
    - [getenv](./command_getenv.md)
    - [getipv4addr](./command_getipv4addr.md)
    - [getipv6addr](./command_getipv6addr.md)
    - [gettime](./command_gettime.md)
    - [getttdir](./command_getttdir.md)
    - [getver](./command_getver.md)
    - [ifdefined](./command_ifdefined.md)
    - [inputbox](./command_inputbox.md)  // Limited
    - [intdim](./command_intdim.md)
    - [listbox](./command_listbox.md)  // Limited
    - [messagebox](./command_messagebox.md)  // Limited
    - [random](./command_random.md)
    - [setdlgpos](./command_setdlgpos.md)
    - [setenv](./command_setenv.md)
    - [setexitcode](./command_setexitcode.md)
    - [show](./command_show.md)
    - [statusbox](./command_statusbox.md)  // Limited
    - [strdim](./command_strdim.md)
    - [uptime](./command_uptime.md)
    - [yesnobox](./command_yesnobox.md)  // Limited

## How to read the syntax

- The syntax in each command page is based on the grammar file `nextnextping/grammer/ttl_parser.g4`.
- In the usage, `<xxx>` is a required parameter and `[xxx]` is an optional parameter.
- In the grammar, the following symbols are used.

| Symbol | Meaning |
| --- | --- |
| `strExpression` | String (`'abc'`, `"abc"`, `#13#10`) or a variable |
| `p11Expression` | Integer (`10`, `$1F`), an expression or a variable. String literals cannot be used. |
| `keyword` | Variable, or an element of an array such as `a[0]` |
| `KEYWORD` | Name of a variable, an array or a label |
| `?` | Can be omitted |
| `*` | Zero or more |
| `+` | One or more |

- Write spaces around `+` and `-` in expressions, such as `a + 1`. `a+1` is a syntax error.
- In the examples, `; => xxx = yyy` shows the value of the variable after the line is executed.

## assert

- This command does not exist in the original ttl, but I created it for evaluation purposes.
    - こんなコマンドは本来(?)のttlにはありませんが、評価用に作成しました。
- If the first argument is 0, the function will terminate abnormally. The same applies if the first argument is false (i.e., zero).
    - 第一引数が0の場合は異常終了します。第一引数が偽(つまりゼロ)の場合も同様です。

```text
assert "intvar"  "strval"+
```

```text
assert  0 = 0  "strval" ; Completes normally
assert  1 = 0  "strval" ; Completes NOT normally
```

## connect

```text
connect <command line parameters>
```

- SSH2, telnet, and serial (COM port) connections are supported. SSH1 connection is not possible.
    - SSH2接続、telnet接続、シリアル(COMポート)接続ができます。SSH1接続はできません。

### telnet connection

- The following example shows a telnet connection.
- If the `nossh` option is not specified, an SSH2 connection will be used.

```text
connect 'myserver:22 /nossh /T=1'  ; telnet and telnet negotiation
connect 'myserver:22 /nossh /T=0'  ; telnet and telnet NOT negotiation
connect 'myserver:22 /nossh'  ; telnet and telnet NOT negotiation
```

### SSH1 connection

### SSH2 connection

- SSH2 connect using python paramiko.
- `/ask4passwd` cannot be used.
    - `/ask4passwd` は使えません。
- SSH1 cannot be used due to security issues.
- If you specify `/1`, it is not supported due to Paramiko security reasons.
- If you omit `/2`, you will connect using SSH2.
- To make an ssh connection, you need a server to connect to.
    - ssh接続をするには接続先のサーバが必要です。

```text
connect 'myserver /ssh    /user=username /passwd=password'
connect 'myserver /ssh /2 /user=username /passwd=password'
connect 'myserver /ssh    /user=username /passwd=password /keyfile=private-key-file'
connect 'myserver /ssh /2 /user=username /passwd=password /keyfile=private-key-file'
```

### Serial connection

- Serial connect using python pyserial.
    - pythonの pyserial を使って接続します。
- Because of the pyserial specification, the parameters passed are different from those of teraterm macros.
    - pyserial の仕様により、渡されるパラメータは teraterm マクロとは異なります。
    - Linuxの場合は `/dev/pts/*` や `/dev/ttyS*` のように指定します。
    - Windowsの場合は `COM0` または `0` のように指定します。
    - Windowsの場合で先頭文字が数字の場合 `COM0` のように内部で `COM` を付与します。

```text
For Linux:
connect '/C=/dev/pts/8'

For Windows:
connect '/C=COM4'
or
connect '/C=4'
```

### command line connection

- '/cmd' goes into the command line.
    - '/cmd'はcommand lineに入ります。
- When starting python, `cmd` is launched on Windows, and `/bin/sh` on other systems.
    - python起動の場合、windowsでは `cmd` 、それ以外では `/bin/sh` が起動します。

```text
connect '/cmd'
```

## logopen

```text
logopen <filename> <binary flag> <append flag> [<plain text flag> [<timestamp flag> [<hide dialog flag> [<include screen buffer flag> [<timestamp type>]]]]]
```

- Causes to start logging.
- Received characters are written to the file `filename`. The file name CANNOT use the format specified in the log settings.
    - ファイル `filename` に受信した文字が書き込まれる。ファイル名はログの設定の書式が利用でき`ない`。
- To change the current directory, use the `changedir` macro.
    - カレントディレクトリを変更するには `changedir` マクロを使用する。
- The `binary flag` is ignored.
- If `append flag` != 0 then append to the file.
- `plain text flag` is ignored.
- If `timestamp flag` != 0 then add the time to the beginning of the log line.
- If `binary flag` != 0 then `plain text flag`, `timestamp flag` is ignored.
- `hide dialog flag` is ignored.
- `include screen buffer flag` is ignored.
- `timestamp type` specifies the format following. The default is `0`.
    - `timestamp type` は 以下の形式を指定する。デフォルトは `0`である。

```text
Value Meaning
0:Local Time
1:UTC
2:Elapsed Time (Logging)
3:Elapsed Time (Connection)
```

## About the restrictions of xxxxbox

- Commands in xxxxbox are ignored
    - `pyttl.py` から直接ttlを呼ぶと、xxxbox系は無視されます。
    - nextnextpingをGUIで起動すると、画面はでますがかなりいい加減に作っています。
        - そもそも論として pingがしたいだけなのになぜTTLを実装した……

## About executing exec

- バッチファイルを実行したとき、コマンドプロンプトが `CP932` を期待しているので、ファイルが `utf-8` ですとフォルダ名が文字化けします。
    - 何が言いたいかというと `filewrite` で書き込んだデータは  `utf-8` です。
        - これでバッチファイルを作って、かつフォルダだったりした場合文字化けします。
        - なので、 `filewrite` は一律  `CP932` で書き込もうかと思ったのですが、通常テキストなどで `utf-8` を期待している場合もありそうなので対処保留としました。
        - 対処方法は検討中。＞ 本家もそうなら放置かな……
- あと、もはやttlとはまったく関係ないですが、
    - Windows で `*.bat` を `\\192.168.1.1\aaa` のようなUNCパス形式で実行するとすべて変な動きをします。
    - そういうときは `pushd` と `popd` を使いましょう。。。

## password

- It is not compatible with TeraTerm.
    - `setpassword2`, `getpassword` は本家では aes-256-ctrで暗号化されていますが、こちらでは Python の `cryptography.fernet.Fernet` を使っています。
    - 何が言いたいのかというと、互換性はありません。
