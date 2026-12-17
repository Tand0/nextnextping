#!/usr/bin/python
# -*- coding: utf-8 -*-
''' ttl_parser_worker の回帰テスト '''
import os
import platform
import re
import socket
import sys
import threading
import time

import pytest

try:
    from nextnextping.grammer import ttl_parser_worker as worker_module
    from nextnextping.pyttl import PyttlTtlPaserWolker
except ModuleNotFoundError:
    sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
    from nextnextping.grammer import ttl_parser_worker as worker_module
    from nextnextping.pyttl import PyttlTtlPaserWolker

IS_LINUX = platform.system().lower() == 'linux'


@pytest.fixture
def run(tmp_path, monkeypatch):
    ''' 一時フォルダで TTL マクロを実行する '''
    monkeypatch.chdir(tmp_path)
    workers = []

    def _run(text):
        worker = PyttlTtlPaserWolker()
        workers.append(worker)
        worker.execute('none.ttl', ['none.ttl'], data=text, ignore_result=True)
        return worker
    yield _run
    for worker in workers:
        worker.stop()


def test_for_continue(run):
    ''' for の中で continue してもカウンタが進む(以前は無限ループ) '''
    worker = run('''
count = 0
for i 1 10
    count = count + 1
    if count > 50 then
        break
    endif
    if i == 3 then
        continue
    endif
next
''')
    assert worker.get_value('count') == 10


@pytest.mark.parametrize('first, last', [(1, 3), (3, 1)])
def test_for_continue_every_time(run, first, last):
    worker = run(f'''
count = 0
for i {first} {last}
    count = count + 1
    if count > 50 then
        break
    endif
    continue
next
''')
    assert worker.get_value('count') == 3


@pytest.mark.parametrize('first, last', [(1, 5), (5, 1), (2, 2)])
def test_for_counter_after_loop(run, first, last):
    ''' ループを抜けた後のカウンタは last のまま '''
    worker = run(f'for i {first} {last}\nx = i\nnext\n')
    assert worker.get_value('i') == last


def test_log_timestamp_line_head(run, tmp_path):
    ''' 行の先頭だけに付き、最後に余分なタイムスタンプは付かない '''
    run('''
logopen 'l.txt' 0 0 0 1 0 0 2
logwrite 'a'
logwrite 'b'#10'c'#10
logclose
''')
    text = (tmp_path / 'l.txt').read_bytes().decode()
    stamp = r'\[0 00:00:0\d\.\d{3}\] '
    assert re.fullmatch(f'{stamp}ab\n{stamp}c\n', text)


def test_filereadln_eof(run, tmp_path):
    ''' 空行では終わらず、終端で result が 1 になる '''
    (tmp_path / 'a.txt').write_bytes(b'one\r\n\r\nthree')
    worker = run('''
fileopen fh 'a.txt' 0
count = 0
while count < 10
    filereadln fh line
    if result == 1 then
        break
    endif
    count = count + 1
endwhile
fileclose fh
''')
    assert worker.get_value('count') == 3


def test_fileclose_closes_handle(run):
    worker = run('''
fileopen fh 'a.txt' 0
filewrite fh 'abc'
''')
    # execute 終了後も fileclose されるまで開いている
    handle = worker.file_handle_list['fh']['file_handle']
    worker.do_fileclose('fh')
    assert handle.closed


def test_reopen_same_handle(run, tmp_path):
    ''' 閉じずに同じハンドルを開き直せる '''
    run('''
fileopen fh 'a.txt' 0
filewrite fh 'abc'
fileopen fh 'b.txt' 0
filewrite fh 'def'
fileclose fh
findfirst fh '*.txt' name
findfirst fh '*.txt' name
findclose fh
''')
    assert (tmp_path / 'a.txt').read_text() == 'abc'
    assert (tmp_path / 'b.txt').read_text() == 'def'


def test_findfirst_matches_whole_name(run, tmp_path):
    for name in ['a.txt', 'a.txt.bak', 'a+b.log']:
        (tmp_path / name).write_text('')
    assert worker_module.MyFindfirst('*.txt').my_list == ['a.txt']
    assert worker_module.MyFindfirst('a+b.*').my_list == ['a+b.log']
    assert worker_module.MyFindfirst('?.txt').my_list == ['a.txt']


def test_findfirst_in_folder(run, tmp_path):
    ''' フォルダ付きの指定、* と ? 以外は通常の文字として扱う '''
    (tmp_path / 'd').mkdir()
    for name in ['b', 'a.txt', 'a[1].txt']:
        (tmp_path / 'd' / name).write_text('')
    find = worker_module.MyFindfirst
    assert find(os.path.join('d', 'a*.txt')).my_list == ['a.txt', 'a[1].txt']
    assert find(os.path.join('d', 'a[1].txt')).my_list == ['a[1].txt']
    assert find(os.path.join('d', '*.*')).my_list == ['.', '..', 'a.txt', 'a[1].txt', 'b']
    assert find(os.path.join('none', '*')).my_list == []


def test_filestat_optional_parameters(run, tmp_path):
    ''' 日時まで、またはサイズだけの指定でも動く '''
    (tmp_path / 'a.txt').write_text('abc')
    worker = run('''
filestat 'a.txt' size1
filestat 'a.txt' size2 mtime
filestat 'a.txt' size3 mtime drive
''')
    assert [worker.get_value(f'size{i}') for i in (1, 2, 3)] == [3, 3, 3]
    assert re.fullmatch(r'\d{4}-\d\d-\d\d \d\d:\d\d:\d\d', worker.get_value('mtime'))
    assert ':' not in worker.get_value('drive')


def test_filestat_missing_file_keeps_variables(run):
    worker = run('''
size = 7
mtime = 'M'
drive = 'D'
filestat 'none' size mtime drive
''')
    assert [worker.get_value(k) for k in ('result', 'size', 'mtime', 'drive')] == [-1, 7, 'M', 'D']


def test_filetruncate_new_file(run, tmp_path):
    worker = run("filetruncate 'new.bin' 5\n")
    assert (tmp_path / 'new.bin').read_bytes() == bytes(5)
    assert 5 not in worker.value_list
    assert worker.get_value('result') == 0


def test_foldercreate_already_exists(run):
    worker = run('''
foldercreate 'dir'
first = result
foldercreate 'dir'
second = result
''')
    assert (worker.get_value('first'), worker.get_value('second')) == (0, 2)  # Tera Term と同じ


def test_strreplace_invalid_regex(run):
    worker = run('''
str = 'abc'
strreplace str 1 '(' 'x'
''')
    assert worker.get_value('result') == -1  # Tera Term と同じ
    assert worker.get_value('str') == 'abc'


@pytest.mark.parametrize('text, pos, regex, newstr, result, expected', [
    ('abcabc', 1, 'b', 'X', 1, 'aXcabc'),
    ('abab', 2, 'a', 'X', 1, 'abXb'),
    ('abc', 1, 'z', 'X', 0, 'abc'),
    ('abc', 0, 'a', 'X', 0, 'abc'),
    ('abc', 9, 'a', 'X', 0, 'abc'),
    ('abc', 1, '(a)(b)', '\\2\\1', 1, '\\2\\1c'),
])
def test_strreplace_first_match(run, text, pos, regex, newstr, result, expected):
    ''' 最初の1か所だけをそのままの文字で置換する(Tera Term と同じ) '''
    worker = run(f"str = '{text}'\nstrreplace str {pos} '{regex}' '{newstr}'\n")
    assert worker.get_value('result') == result
    assert worker.get_value('str') == expected


def test_folderdelete_result(run):
    worker = run('''
foldercreate 'dir'
folderdelete 'dir'
first = result
folderdelete 'dir'
second = result
''')
    assert (worker.get_value('first'), worker.get_value('second')) == (0, 2)


def test_dispstr_number(run, capsys):
    run("num = 66\ndispstr 'A' num 'C'\n")
    assert 'ABC' in capsys.readouterr().out


def test_getttdir_is_string(run):
    worker = run('''
getttdir dir
strconcat dir '/x'
''')
    assert worker.get_value('dir').endswith('/x')


def test_checksum_width(run, tmp_path):
    ''' 8/16/32 ビット幅で計算する '''
    data = b'\x7f' * 1000  # 合計 = 0x1F018
    (tmp_path / 'sum.bin').write_bytes(data)
    text = data.decode()
    worker = run('')
    for bits, expected in [(8, 0x18), (16, 0xF018), (32, 0x1F018)]:
        getattr(worker, f'do_checksum{bits}')('x', text)
        assert worker.get_value('x') == expected
        getattr(worker, f'do_checksum{bits}file')('y', 'sum.bin')
        assert worker.get_value('y') == expected


def test_elapsed_timestamp(run, monkeypatch):
    worker = run('')
    now = time.time()
    monkeypatch.setattr(worker_module.time, 'time', lambda: now)
    start = now - (((1 * 24 + 2) * 60 + 3) * 60 + 4)
    assert worker.get_timestamp_elapsed(start) == '[1 02:03:04.000] '
    assert worker.get_timestamp_elapsed(None) == '[0 00:00:00.000] '


def test_exec_arguments(run, tmp_path):
    ''' 引数も含めてコマンドを実行する '''
    run("exec 'echo hello> out.txt' 'hide' 1\n")
    assert (tmp_path / 'out.txt').read_text().strip() == 'hello'


def test_connect_os_error(run, monkeypatch):
    ''' タイムアウト等でも例外で止まらず result が 0 になる '''
    def fake_connect(*args, **kwargs):
        raise TimeoutError('timed out')
    monkeypatch.setattr(worker_module.paramiko.SSHClient, 'connect', fake_connect)
    worker = run("connect 'localhost:1 /ssh /user=a /passwd=b'\n")
    assert worker.get_value('result') == 0
    assert 'TimeoutError' in worker.get_value('error')


def test_testlink_cmd(run):
    ''' /cmd 接続でも testlink が使える '''
    worker = run('''
testlink
before = result
connect '/cmd'
testlink
during = result
closett
testlink
after = result
''')
    assert [worker.get_value(x) for x in ('before', 'during', 'after')] == [0, 2, 0]


def test_shell_exit_is_detected():
    ''' プロセスが終了したら非アクティブになる '''
    shell = worker_module.MyShell('exit')
    try:
        limit = time.time() + 10
        while shell.is_active() != 0 and time.time() < limit:
            time.sleep(0.05)
        assert shell.is_active() == 0
    finally:
        shell.close()


@pytest.mark.skipif(not IS_LINUX, reason='pexpect.spawn は Linux 専用')
def test_pexpect_recv_and_close():
    shell = worker_module.MyPexpect()
    shell.result = 'abcdefgh'
    # 分割して受信しても文字が欠けない
    assert shell.recv(3) + shell.recv(3) + shell.recv(3) == b'abcdefgh'
    shell.close()
    shell.close()  # 2回閉じてもエラーにならない
    assert shell.is_active() == 0
    assert shell.recv(1) == b''


def test_telnet_unknown_will_replies_once():
    ''' 未対応の WILL には DONT を1回だけ返す '''
    sent = []

    class Telnet(worker_module.MyTelnetT1):
        def send_binary(self, message):
            sent.append(message)

    telnet = Telnet(None)
    sent.clear()
    telnet.change_stream(b'\xff\xfb\x05')
    assert sent == [b'\xff\xfe\x05']


def send_with_limit(shell):
    ''' 送信が終わらないときは 10 秒で打ち切って失敗にする '''
    worker = PyttlTtlPaserWolker()
    worker.shell = shell
    timer = threading.Timer(10, worker.stop)
    timer.start()
    try:
        worker.do_sendln([])
        worker.do_sendbreak()
        assert not worker.end_flag, '送信が終わらない'
        worker.do_testlink()
        return worker.get_value('result')
    finally:
        timer.cancel()
        worker.stop()


@pytest.mark.parametrize('reset', [False, True])
def test_send_after_telnet_disconnect(reset):
    ''' 相手が切断した後の send で止まらない(以前は無限ループ) '''
    with socket.create_server(('127.0.0.1', 0)) as server:
        client = socket.create_connection(server.getsockname())
        peer, ignore = server.accept()
        if reset:
            client.sendall(b'unread')  # 未読を残して閉じると RST になる
            time.sleep(0.1)
        peer.close()
        assert send_with_limit(worker_module.MyTelnetT0(client)) == 0


def test_send_after_cmd_exit():
    ''' /cmd のプロセスが終了した後の send で止まらない '''
    shell = worker_module.MyShell('exit')
    limit = time.time() + 10
    while shell.is_active() != 0 and time.time() < limit:
        time.sleep(0.05)
    assert send_with_limit(shell) == 0


def test_send_after_serial_close():
    ''' シリアルポートがエラーで閉じた後の send で止まらない '''
    shell = worker_module.MySerial.__new__(worker_module.MySerial)
    shell.read_ser = None
    shell.data = b''
    assert send_with_limit(shell) == 0


class FakeChannel:
    ''' paramiko の Channel の代わり '''
    def __init__(self, error):
        self.active = True  # 本物と同じく、閉じても変わらない
        self.closed = False
        self.error = error

    def recv_ready(self):
        return False

    def send_ready(self):
        return True  # 切断済みの Channel は True を返す

    def send(self, message):
        raise self.error

    def close(self):
        self.closed = True


def test_send_after_ssh_disconnect():
    ''' SSH が切断済みでもエラーで止まらない '''
    assert send_with_limit(FakeChannel(OSError('Socket is closed'))) == 0


def test_send_timeout_is_reported():
    ''' 接続中に送れなかったときは黙って捨てない '''
    with pytest.raises(socket.timeout):
        send_with_limit(FakeChannel(socket.timeout('timed out')))


@pytest.mark.parametrize('text', ['loginfo name', "name = ''\nloginfo name", "loginfo 'abc'"])
def test_loginfo_is_unsupported(run, text):
    ''' 変数が未定義でも、未対応のコマンドだと分かるエラーになる '''
    with pytest.raises(TypeError, match='Unsupported command=loginfo'):
        run(text + '\n')


def run_with_limit(worker, text):
    ''' マクロが終わらないときは 20 秒で打ち切って失敗にする '''
    timer = threading.Timer(20, worker.stop)
    timer.start()
    try:
        worker.execute('none.ttl', ['none.ttl'], data=text, ignore_result=True)
        assert not timer.finished.is_set(), '待ちが終わらない'
    finally:
        timer.cancel()
        worker.stop()


# timeout は設定しない(無限待ちの設定)
AFTER_CLOSE = '''
wait 'none' 'last'
before = result
wait 'never'
after_wait = result
waitln 'never'
after_waitln = result
recvln
recvln
after_recvln = result
testlink
link = result
'''


def check_after_close(worker):
    names = ('before', 'after_wait', 'after_waitln', 'after_recvln', 'link')
    assert [worker.get_value(x) for x in names] == [2, 0, 0, 0, 0]


class SshServer(worker_module.paramiko.ServerInterface):
    def __init__(self):
        self.shell = threading.Event()

    def check_auth_password(self, username, password):
        return worker_module.paramiko.AUTH_SUCCESSFUL

    def check_channel_request(self, kind, chanid):
        return worker_module.paramiko.OPEN_SUCCEEDED

    def check_channel_pty_request(self, *args):
        return True

    def check_channel_shell_request(self, channel):
        self.shell.set()
        return True


@pytest.mark.parametrize('abrupt', [False, True])
def test_wait_after_ssh_disconnect(abrupt):
    ''' SSH サーバーが切断したら wait 系が終わる '''
    paramiko = worker_module.paramiko
    key = paramiko.ECDSAKey.generate()

    def serve(server):
        sock, ignore = server.accept()
        transport = paramiko.Transport(sock)
        transport.add_server_key(key)
        handler = SshServer()
        transport.start_server(server=handler)
        channel = transport.accept(10)
        handler.shell.wait(10)
        channel.sendall(b'last')
        time.sleep(0.5)
        if abrupt:
            sock.close()  # SSH の終了手順なしで切る
            transport.close()
        else:
            channel.close()
            time.sleep(1)
            transport.close()

    with socket.create_server(('127.0.0.1', 0)) as server:
        thread = threading.Thread(target=serve, args=(server,), daemon=True)
        thread.start()
        port = server.getsockname()[1]
        worker = PyttlTtlPaserWolker()
        run_with_limit(worker, f"connect '127.0.0.1:{port} /ssh /user=a /passwd=b'\n" + AFTER_CLOSE)
        check_after_close(worker)
        thread.join(10)


def test_wait_after_telnet_disconnect():
    ''' telnet サーバーが切断したら wait 系が終わる '''
    def serve(server):
        sock, ignore = server.accept()
        sock.sendall(b'last')
        sock.close()

    with socket.create_server(('127.0.0.1', 0)) as server:
        threading.Thread(target=serve, args=(server,), daemon=True).start()
        port = server.getsockname()[1]
        worker = PyttlTtlPaserWolker()
        run_with_limit(worker, f"connect '127.0.0.1:{port} /nossh'\n" + AFTER_CLOSE)
        check_after_close(worker)


def test_wait_after_cmd_exit():
    ''' /cmd のプロセスが終了したら wait 系が終わる '''
    worker = PyttlTtlPaserWolker()
    run_with_limit(worker, '''
connect '/cmd'
sendln 'exit'
wait 'never'
after = result
testlink
''')
    assert worker.get_value('after') == 0
    assert worker.get_value('result') == 0


def test_wait_after_serial_error():
    ''' シリアルポートが外れたら wait が終わる '''
    class Port:
        def flush(self):
            raise OSError('device removed')

        def close(self):
            pass

    worker = PyttlTtlPaserWolker()
    worker.shell = worker_module.MySerial.__new__(worker_module.MySerial)
    worker.shell.read_ser = Port()
    worker.shell.data = b'last'
    timer = threading.Timer(10, worker.stop)
    timer.start()
    try:
        worker.invoke_wait(['last'])
        assert worker.get_value('result') == 1
        worker.invoke_wait(['never'])
        assert worker.get_value('result') == 0
        assert not worker.end_flag, '待ちが終わらない'
    finally:
        timer.cancel()
        worker.stop()
