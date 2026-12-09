# Context

## きっかけ

PR #810 と #815 が 2026 年 12 月 3 日、1 分もあけずにマージされた。2026 年 12 月 9 日時点でオープンな PR は 21 件。#810 は COAZ framework の `evaluations` エントリーに `for_each` のファンアウトを加える。#815 は Token Issuance Profile で、authorization details の型ごとのバインディングがセルごとの評価を置き換え、独自の分解を定められるようにする。

## なぜ重要か

このリポジトリには、2026 年 1 月 12 日から OpenID Final Specification である AuthZEN Authorization API 1.0 と、その上に作られたドラフトプロファイル群がある。プロファイルのいくつかは、このサイトが追っているほかの仕様、つまり OAuth のトークン発行と Token Exchange、MCP、CIBA、Deferred Token Response に関わる。ここでの変更は、PDP、PEP、PDP を呼び出す認可サーバーを作る人に影響する。

## 未解決の問い

- COAZ-MCP は `for_each` を許すか。許すなら上限はいくつか。
- オープンの PR（#735、#734、#813、#802、#790、#818）のうち、既存の挙動を変えるのはどれか。#734 は宣言された写像の置き場をツールの `_meta` に移すもので、#818 はメタデータの取得に失敗した PEP が既定のパスに切り替えることを禁じるものである。
- 1.0 の errata 版（#790）はいつ出るか。#653 と #792 は errata ブランチにマージされたが、`main` にはまだ入っていない。
