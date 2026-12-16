#!/usr/bin/python
# -*- coding: utf-8 -*-
''' nextnextping.py の画面を使わない部分のテスト '''
import json
import os
import platform
import sys
import time

import pytest

pytest.importorskip('tkinter')
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from nextnextping import nextnextping as gui  # noqa: E402

IS_LINUX = platform.system().lower() == 'linux'


class DummyRoot:
    def after(self, _, func):
        func()


@pytest.fixture
def app(tmp_path):
    app = gui.NextNextPing()
    app.init = {'setting': str(tmp_path / 'setting.txt')}
    app.root = DummyRoot()
    return app


def test_load_log_uses_selected_file(app, tmp_path, monkeypatch):
    selected = tmp_path / 'other.json'
    selected.write_text(json.dumps({'ping': {}}), encoding='utf-8')
    monkeypatch.setattr(gui.filedialog, 'askopenfilename', lambda **_: str(selected))
    monkeypatch.setattr(app, 'update_setting', lambda: None)
    app.load_log()
    assert app.log == {'ping': {}}


def test_filedialog_cancel_clears_result(app, monkeypatch):
    class Event:
        def set(self):
            pass
    app.result = 'old'
    monkeypatch.setattr(gui.filedialog, 'askopenfilename', lambda **_: '')
    app.show_filedialog(Event(), 'title')
    assert app.result is None


def test_target_filename_removes_quotes(app):
    values = ['', '', '127.0.0.1', 1, 1, '', '', 'a"b\'c', '', '', '', '', '']
    assert app.get_target_filename(1, values) == '1001_ok_abc_ping_127-0-0-1.ttl'


def test_ttl_result_create_error(app, monkeypatch):
    def broken(*_):
        raise ImportError('broken')
    monkeypatch.setattr(gui, 'NextNextTtlPaserWolker', broken)
    app.log = {'ttl': {'a.ttl': {}}}
    thread = gui.MyThread()
    thread.set_therad(app, None, [])
    assert not thread.ttl_result('ttl', 'a.ttl')
    assert 'broken' in app.log['ttl']['a.ttl']['stdout']


@pytest.mark.skipif(IS_LINUX, reason='Windows 専用')
def test_windows_process_ends_at_eof():
    ''' コマンドが終わったらタイムアウトまで待たずに終わる '''
    process = gui.MyWindowsProcess(['cmd.exe', '/c', 'echo hello'])
    text = ''
    try:
        while True:
            char = process.read(1)
            if char is None:
                break
            text += char
        assert text.strip() == 'hello'
        assert process.default_locale.isdigit()
    finally:
        process.close()


@pytest.mark.skipif(not IS_LINUX, reason='Linux 専用')
def test_linux_process_read_and_close():
    process = gui.MyLinuxProcess('echo hello')
    process.result = 'abcd'
    assert process.read(3) + process.read(3) == 'abcd'
    limit = time.time() + 10
    while process.child is not None and time.time() < limit:
        if process.readable():
            process.read(1)
    process.close()
    process.close()
