# LaTeX

Windows 用の LaTeX テンプレートです。日本語の[レポート](templates/article-ja/main.tex)・[章立ての報告書](templates/report-ja/main.tex)・[英語の記事](templates/article-en/main.tex)を選べます。

## 操作方法

### 1. 環境構築

1. （既にWSL2以降が利用可能な場合操作は不要）\
スタートメニューで「PowerShell」を検索し、右クリック → 管理者として実行。\
次の行を貼り付けて Enter を押し、完了したらパソコンを再起動。

   ```powershell
   wsl --install --no-distribution
   ```

2. [Docker Desktop](https://docs.docker.com/desktop/setup/install/windows-install/) と [VS Code](https://code.visualstudio.com/download) をインストール
3. VS Code で `Ctrl + Shift + X` を押し、`Dev Containers` を検索してインストール
4. [配布ページ](https://github.com/Kashiwade-music/latex-template) で Code → Download ZIP を選択。ダウンロードした ZIP ファイルを展開。

### 2. 執筆

1. Docker Desktop を起動。VS Code の「ファイル」→「フォルダーを開く」で、展開した中の `compose.yaml` が入っているフォルダーを開く。
2. `F1` を押し、[Dev Containers: Reopen in Container](https://code.visualstudio.com/docs/devcontainers/containers) を選択。初回はダウンロードに時間がかかる。
3. 新規作成時は、開いたフォルダーの中に原稿用のフォルダーを作る。[templates → article-ja → main.tex](templates/article-ja/main.tex) をそこにコピーし、コピーしたTeXファイルを開く。
4. 本文を編集して `Ctrl + S` で保存します。初回だけ `Ctrl + Alt + V` で PDF を開きます。以降は保存するたびにプレビューが更新されます。

PDF は原稿フォルダー内の `build/main.pdf` に自動で保存される。
