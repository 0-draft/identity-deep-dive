# Context

## Trigger

リポジトリ `openid/aauth-protocol` が OpenID トラックの deep dive 候補として選ばれた。`subject.json` の `ai_note` は空であり、他の理由は記録されていない。

## Why This Matters

このリポジトリは AAuth Protocol 1.0 ドラフトを保持している。これはエージェントからリソースへの認可と ID クレームの取得のための認可プロトコルであり、OpenID Foundation AAuth Working Group が作業し、draft-hardt-oauth-aauth-protocol-11 として寄稿された。5 つのアクセスモードと governance レイヤーを定義し、OpenID Signature Keys を基盤とする。オープンなプルリクエスト (#23、#24、#32、#36) は、ドラフトがまだ変化していることを示す。提供された資料は README とプルリクエストの題名だけであるため、この初稿ではプロトコルのメッセージを説明できない。

## Open Questions

- 仕様本文が各モードに何を定義しているか、また「PS」が何の略か。
- agent governance が何を対象とするか。
- オープンなプルリクエスト #23、#24、#32、#36 が何を変更し、draft-hardt-oauth-aauth-protocol-11 との互換性に影響するか。
