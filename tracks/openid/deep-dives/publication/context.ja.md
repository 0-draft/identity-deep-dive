# Context

## きっかけ

`subject.json` は `openid/publication` を `openid` トラックのリポジトリ（`kind: repo`）として挙げている。`ai_note` は空であり、候補として選ばれたこと以外の理由は資料に示されていない。提供された `spec.txt` には FAPI 2.0 Security Profile の三つの版（`-04`、`-05`、`-final`）が含まれ、いずれもコミット `f4ecd7f45118780829e082b05a50e30f36d4dbc8` のものである。

## なぜ重要か

このリポジトリは、OpenID ワーキンググループの草案と openid.net/specs 上の公開版との間にある関門である。その規則（ブランチパターン `propose/{wg-name}`、フォーク非対応、HTML、ソース、`.zip` の必須ファイル、2 桁の草案番号）が、何がいつ公開されるかを決める。最近のプルリクエストは、OpenID Signature Keys、AAuth 系、OpenID Federation Well-Known Binding など多くの新しい草案がここを通っていることを示す。保持されている FAPI 2.0 Security Profile のソースは、公開された仕様がどのようなものかの実例である。

## 未解決の問題

- `SECRETARY-ADMIN.md` はワーキンググループのチームに Write 権限を与え、コードオーナーレビューに頼っている。レビュー前に `propose/` ブランチへ push する内容を制限するものはあるか。
- `-final` の FAPI 2.0 ファイルが `seriesInfo` の値に `fapi-security-profile-2_0-05` を持つことが意図されたものか。
- `-05` と `-final` に残る `I-D.ietf-oauth-security-topics` の引用が、節番号も同じである `RFC9700` を今後は指すべきか。
