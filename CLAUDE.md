# CLAUDE.md

nextnextping リポジトリで作業するときの手順です。応答は日本語で行います。

## Python の実行環境

- Python は WSL の中で実行する。
- 必要な pip パッケージは、リポジトリ直下の `.venv` に入れる（git 管理外）。システム側には入れない。
- `.venv` がないときは WSL の中で作る。

    ```shell
    cd /mnt/d/gitwork/nextnextping
    python3 -m venv .venv
    . .venv/bin/activate
    pip install 'ansible-core==2.20.1' paramiko antlr4-python3-runtime==4.13.2 \
        uptime pexpect cryptography pyserial pytest flake8 markdown pygments pyyaml build twine
    ```

- `make.py` は途中で `cmd.exe /C python` と `cmd.exe /C pytest` を呼ぶ。exe の作成に必要なので、Windows 側にも Python、pytest、pyinstaller と依存パッケージがいる。

## ビルド手順

1. `./mybuild.py` の `VERSION =` の数字を上げる。最後が 0 になる数値は使わない（例: 1.39 の次は 1.41）。
2. WSL を起動し、`.venv` を有効にして `forwsl2` で `make.py` を実行する。

    ```shell
    cd /mnt/d/gitwork/nextnextping
    . .venv/bin/activate
    cd forwsl2
    python3 make.py
    ```

3. すべての pytest にパスし、ansible の結果が `failed=0` であることを確認する。
4. `dist/` に `tand0-ttl-<VERSION>.1.zip`、`tand0-ttl-<VERSION>.1.tar.gz`、`tand0-makedoc-<VERSION>.1.tar.gz` ができたことを確認する。

pytest だけを WSL で実行するときは、リポジトリ直下で `.venv` を有効にして `pytest` を実行する。

### Windows 側の python が見つからないとき

Microsoft Store 版 Python の更新後、`WindowsApps\python.exe` のエイリアスが古い版を指したままになり、「python.exe が見つかりません」で失敗することがある。
パッケージ別フォルダのエイリアスが使えるなら、Git Bash から PATH の先頭に加えて WSL を起動する。

```shell
A="$LOCALAPPDATA/Microsoft/WindowsApps/PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0"
PATH="$(cygpath -u "$A"):$PATH" wsl
```

## 注意点

- `forwsl2/collections/.../ttl/plugins/module_utils/` は、ビルド時に `nextnextping/grammer/` からコピーされる。修正は `nextnextping/grammer/` 側で行う。
- `nextnextping/grammer/version.py`、`forwsl2/site_import.yml`、コレクションの `README.md` と `docs/` はビルドで自動生成される。直接編集しない。
- `ttl_parser_lexer.py`、`ttl_parser_parser.py` などは ANTLR の生成物なので編集しない。
- `*.key` と `.pypirc` は秘密情報なのでコミットしない。
- git は Windows 側で使う。WSL の git では改行コードの違いで全ファイルが変更扱いになる。
- `ansible-playbook site_pypi.yml` は PyPI へ公開する処理なので、明示的に依頼されたときだけ実行する。
