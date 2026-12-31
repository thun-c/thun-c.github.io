---
name: update-portfolio
description: ポートフォリオのトップページ（ルートの index.html）を更新する手順。書籍・記事・登壇・動画出演・受賞・メディア・ツール・ゲームなどのカードの追加、文言や誤字の修正、並べ替え、画像やリンクの変更、レイアウト変更など、トップページの表示が変わる作業では必ず使う。ルートの index.html は生成物なので直接編集せず、portforio/portforio.md を直して generate_portfolio.py を実行する。
---

# ポートフォリオの更新

ルートの `index.html` は生成物。直接編集すると、次の生成で変更が消える。

| 変えたいもの | 編集するファイル |
|---|---|
| カード、文言、並び順、リンク | `portforio/portforio.md` |
| 全カード共通のHTML構造、head、SNSリンク | `template.html` |
| 見た目 | `portforio/portforio.css` |
| 画像 | `portforio/img/bigcards/`（大）、`portforio/img/cards/`（通常） |

`game/`、`visualizer/`、`one_player_maze/` 内のHTMLはこの生成の対象外。
ただし、それらへのリンクをトップページに載せるときは、この手順でカードを追加する。

## 手順

コマンドはリポジトリのルートで実行する。`jinja2` がなければ `requirements.txt` から入れる。

1. 編集前に、mdとHTMLのずれを調べる（ファイルは書き換えない）。

   ```bash
   python3 .agents/skills/update-portfolio/scripts/check_sync.py
   ```

   差分が出たら、`-` の行は `index.html` にだけある内容で、生成すると消える。
   HTMLに直接加えられた変更なら、先に `portforio/portforio.md` か `template.html` へ書き戻す。
   mdを編集済みで未生成の場合や、フッターの年だけの差分は問題ない。
2. 上の表に従って元のファイルを編集する。
3. 生成する。

   ```bash
   python3 generate_portfolio.py
   ```

   このスクリプトは失敗しても終了コードが0のことがある。`Successfully generated` の表示を確認する。
4. `check_sync.py` をもう一度実行し、`OK` になることを確認する。
5. `git diff index.html` を見て、意図した変更だけが入っていることを確認する。
6. コミットを頼まれたら、元のファイル、`index.html`、新しい画像を同じコミットに含める。

## カードの書き方

```markdown
### タイトル
https://example.com/
![代替テキスト](portforio/img/bigcards/example.png){type=special}
主催や出版社 / 2026
説明文（1行が1段落になる）
```

- `{type=special}` を付けると横幅いっぱいの大きいカード、付けなければ通常カードになる。
- 表示順はmdに書いた順。大きいカードは各セクションの先頭側にまとめる。
- リンクは、URLだけの行、`[文字](URL)` だけの行、`.html` で終わる相対パスだけの行のどれか。リンクと画像は省略できる。
- セクションは `---`、`id:`、`icon:`、`## 見出し` の順で始める。
- 年、出版社、イベント名などは公式ページで確認し、分からないことは推測で書かない。
