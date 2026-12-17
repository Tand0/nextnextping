#!/usr/bin/python
# -*- coding: utf-8 -*-
''' docs/command_*.md のリンク切れと、実際の動作との食い違いを検査する '''
import pathlib
import platform
import re
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
try:
    from nextnextping.pyttl import PyttlTtlPaserWolker
except ModuleNotFoundError:
    sys.path.insert(0, str(ROOT))
    from nextnextping.pyttl import PyttlTtlPaserWolker

DOCS = ROOT / 'docs'
PAGES = sorted(DOCS.glob('command_*.md'))
SECTIONS = ['Command name', 'Syntax', 'Description of this command', 'Input examples', 'Remarks', 'Example', 'See also']
MARK = '@@check'


class DocWorker(PyttlTtlPaserWolker):
    ''' 例の中の「; => 変数 = 値」の位置で値を確認する '''
    def __init__(self, checks):
        super().__init__()
        self.checks = checks
        self.count = 0

    def set_log(self, strvar):
        for number in re.findall(MARK + r'(\d+)@', strvar):
            for name, expected in self.checks[int(number)]:
                assert self.get_value(name) == expected, name
            self.count = self.count + 1


def get_section(text, title):
    result = re.search(rf'^## {re.escape(title)}\n(.*?)(?=^## |\Z)', text, re.M | re.S)
    assert result, title
    return result.group(1)


def make_macro(example):
    ''' 期待値のコメントを確認用のコマンドに置き換える '''
    system = 'WSL' if platform.system().lower() == 'linux' else 'Windows'
    lines = []
    checks = []
    for line in example.splitlines():
        lines.append(line)
        result = re.search(r'; => (?:\((\w+)\) )?(.*)$', line)
        if not result or (result.group(1) and result.group(1) != system):
            continue
        check = []
        for name, text, number in re.findall(r"(\w+) = (?:'([^']*)'|(-?\d+))", result.group(2)):
            check.append((name, int(number) if number else text))
        assert check, line
        lines.append(f"dispstr '{MARK}{len(checks)}@'")
        checks.append(check)
    return '\n'.join(lines) + '\n', checks


@pytest.mark.parametrize('page', PAGES, ids=lambda page: page.stem)
def test_command_page(page, tmp_path, monkeypatch):
    text = page.read_text(encoding='utf-8')
    assert re.findall(r'^## (.*)$', text, re.M) == SECTIONS
    #
    example = re.search(r'```text\n(.*?)```', get_section(text, 'Example'), re.S).group(1)
    inputs = re.search(r'```text\n(.*?)```', get_section(text, 'Input examples'), re.S).group(1)
    macro, checks = make_macro(example)
    monkeypatch.chdir(tmp_path)
    #
    # 文法に合っていること
    for data in (inputs, example):
        worker = DocWorker([])
        worker.include_only('none.ttl', data)
        worker.stop()
    #
    if '; Requires ' in example:
        return  # 接続先などが必要なので実行しない
    worker = DocWorker(checks)
    try:
        if 'stops the macro with an error' in example:
            with pytest.raises(TypeError, match='Unsupported command'):
                worker.execute('none.ttl', ['none.ttl'], data=macro, ignore_result=True)
        else:
            worker.execute('none.ttl', ['none.ttl'], data=macro, ignore_result=True)
            assert worker.count == len(checks)
            assert list(tmp_path.iterdir()) == []  # 例で作ったファイルは残さない
    finally:
        worker.stop()


def test_syntax_matches_grammar():
    ''' 各ページの文法が ttl_parser.g4 と一致すること '''
    grammar = (ROOT / 'nextnextping/grammer/ttl_parser.g4').read_text(encoding='utf-8')
    rules = dict(re.findall(r"^\s+[|:] ('\w+')([^\n]*)", grammar, re.M))
    for page in PAGES:
        text = page.read_text(encoding='utf-8')
        syntax = get_section(text, 'Syntax').split('Grammar', 1)[1]
        for name in re.findall(r'^- (`\w+`)', get_section(text, 'Command name'), re.M):
            name = name.replace('`', "'")
            assert ' '.join((name + rules[name]).split()) in syntax, page.name


def test_links():
    linked = set()
    for page in [DOCS / 'command.md', *PAGES]:
        text = page.read_text(encoding='utf-8')
        assert 'teratermproject.github.io' not in text
        for target in re.findall(r'\]\(\./([^)#]+)', text):
            assert (DOCS / target).is_file(), f'{page.name} -> {target}'
            if page.name == 'command.md':
                linked.add(target)
    assert {page.name for page in PAGES} <= linked
