# Deep Dive: draft-ietf-oauth-status-list

> 一言で言うと: Token Status List（TSL）は、多数のトークンの失効・一時停止の状態を、圧縮して署名した 1 つのビット配列にまとめる。リライングパーティは、トークンごとに発行者へ問い合わせる代わりに、この配列を取得して添字で参照する。

## 概要

- JOSE または COSE で保護されたトークン（JWT、SD-JWT、SD-JWT VC、CWT、SD-CWT、ISO mdoc）は、発行者による失効や一時停止などにより、時間とともに意味が変わりうる。リライングパーティには、それを相互運用可能な形で知る手段が必要である（Section 1）。
- このドラフトは Status List を定義する。これは、各 Referenced Token が発行時に割り当てられた添字で 1、2、4、8 ビットのブロックを持つバイト配列であり、ZLIB 形式の DEFLATE で圧縮される（Section 4.1）。
- Status List は、署名または MAC で保護された Status List Token に格納される。Status List Token は JWT または CWT として定義される（Section 5）。Referenced Token は、`idx` と `uri` を持つ `status_list` を含む `status` クレームでそれを指す（Section 6）。
- 多数のトークンが 1 つのリストを共有するため、発行者はリライングパーティがどのトークンを確認しているかを知ることができない。ドラフトはこれを herd privacy と呼ぶ（Section 1.1、12.1）。
- ドラフトはまた、状態メカニズム（JWT 用と CWT 用）と Status Type の IANA レジストリを作成し、他のメカニズムを `status` クレームの下に追加できるようにする（Section 1.5、14.2、14.4、14.5）。

## 仕組み

```mermaid
sequenceDiagram
    participant I as Issuer
    participant SI as Status Issuer
    participant SP as Status Provider
    participant H as Holder
    participant RP as Relying Party
    I->>H: status_list の idx と uri を含む Referenced Token
    I->>SI: 状態の更新
    SI->>SP: 署名済み Status List Token
    H->>RP: Referenced Token を提示
    RP->>SP: Accept statuslist+jwt または statuslist+cwt で uri に GET
    SP-->>RP: Status List Token
    RP->>RP: トークンを検証し、lst を展開し、idx のビットを読む
```

1. Issuer は、添字 `idx` と Status List Token の `uri` を持つ `status.status_list` を含む Referenced Token を発行する。各トークンには異なる添字が割り当てられる（Section 4.1、6.2）。
2. Issuer は状態の変更を Status Issuer に渡す。Status Issuer は該当する添字のビットを設定し、配列を圧縮して Status List Token として署名する（`typ` は `statuslist+jwt`、COSE の `type` は `application/statuslist+cwt`）。Status Provider がそれを配信する（Section 1、5）。
3. Holder は Referenced Token を Relying Party に提示する。Relying Party はまず署名や有効期限を含めて Referenced Token を検証する。それが成功した場合に限り、状態を評価する（Section 8.3）。
4. Relying Party は `uri` に HTTP GET を送り、2xx の応答と対応するコンテントタイプで Status List Token を受け取る。リダイレクトは許可されており、クライアントは従うべきである（SHOULD）（Section 8.1、8.2）。
5. Relying Party は Status List Token を検証し、`sub` が `uri` と等しいこと、`exp` と `ttl` を確認し、リストを展開して `idx` のビットを読み、その値を Status Type として解釈する。`0x00` は VALID、`0x01` は INVALID、`0x02` は SUSPENDED である（Section 7、8.3）。

## ユースケース

- SD-JWT VC や ISO mdoc のクレデンシャルを発行する政府または企業の発行者が、どの検証者がどのクレデンシャルを確認したかを知ることなく、数百万の保有者のクレデンシャルを失効させる（Section 1.1、1.3、12.1）。
- 認可サーバーが、[RFC7662] によるトークンごとのイントロスペクションの代わりに、状態リストで発行済みアクセストークンの状態を管理し、発行者への問い合わせを減らす（Section 1.1）。
- 発行者が、`SUSPENDED` と 2 ビットのリストでクレデンシャルを一時的に停止する。ドラフトは、これが VALID や INVALID より多くの情報を漏らすと警告している（Section 7.1、12.8）。
- 運用者が、署名済み Status List Token を CDN などの第三者の Status Provider に置き、検証者が `ttl` と `exp` に従ってキャッシュする（Section 12.6、13.6、13.7）。
- 制約のある環境やオフライン環境の検証者が、Status List Aggregation エンドポイントを通じて発行者のすべてのリストを事前に取得する（Section 9）。

## 今なぜ重要か

- **きっかけ**: 選定時のメモによると、複数添字によるグループ状態の提案と、それに対する反対意見（トークンごとに 1 つの状態、リンク可能性）が、ドラフトが RFC に近づく中でメーリングリストで議論されている。このドラフトについて記録されている Datatracker の状態は、Active、RFC-Ed-Ack、Expert Reviews OK、Version Changed - Review Needed、RFC Ed Queue、Blocked、Submitted to IESG for Publication である。投入された資料にはメーリングリストのメッセージが含まれないため、その提案自体はここでは検討していない。
- **根拠となる出典**: ドラフトは、Status List が Referenced Token ごとにちょうど 1 つの状態を表すと述べ（Section 7）、1 つのトークンに複数の状態を持たせないことを設計目標に挙げている（Section 1.3）。`uri` と `idx` の組は追跡可能なデータとして扱われている（Section 12.5）。
- **期待される影響**: このメカニズムは、SD-JWT VC、SD-CWT、ISO mdoc のエコシステムが参照する状態の層である。トークンごとに 1 つの状態というモデルや `status_list` の形を後から変えると、Section 4 の符号化と Section 6 のクレームを実装したすべてに影響する。

## 変更点

- 仕様・文書の変更の要約: リビジョン -21 は編集上の変更である。Document History には "editorial fixes - line width of examples, types of code blocks etc." とある。差分もこれと一致しており、規範的な本文は変わっていない。
  - SD-JWT VC と SD-CWT への参考文献は `[I-D.ietf-oauth-sd-jwt-vc]`（現在は draft-ietf-oauth-sd-jwt-vc-16）と `[I-D.ietf-spice-sd-cwt]`（現在は draft-ietf-spice-sd-cwt-08）に名称が変わった。
  - Section 4.2 と 4.3 のバイト配列の例が整形し直され、Section 5.1 の例には "in the form header.payload" という説明が付いた。
  - Section 14.3.1 と 14.5.2 の IANA レジストリの各項目の前に、名前の行が追加された。
  - Section 5.2 と 6.3 の注釈付き CBOR 16 進の例はインデントが直され、それぞれ 1 行の注釈が `...` に置き換えられた。
  - 有効期限は 2026 年 12 月 23 日になった。
- 互換性・移行上の懸念: 差分はクレーム名、CBOR のキー、Status Type の値、処理規則のいずれも変えていないため、-20 の実装に変更は不要である。ドラフトには依然として未割り当ての値がある。CWT のクレームキーは 65535、65533、65534 が要求されており、CoAP Content-Format ID と EKU の OID は `TBD` である（Section 5.2、10、14.3.1、14.8、14.9）。要求されたキーの値を実装に固定している場合は、IANA が同じ番号を割り当てることに依存する。

## 技術分析

- 脅威モデルへの影響:
  - 完全性は、トランスポートのセキュリティではなく Status List Token の署名または MAC に依拠するため、第三者によるホスティングが許容される（Section 5、11、12.6）。Relying Party は署名が無効なトークンを拒否しなければならない（MUST）（Section 5.1、5.2）。
  - MAC は許容されるが、MAC 鍵をすべての検証者と共有する必要があるため、ドラフトは署名を既定とするよう実装者に求めている（Section 11.6）。
  - ドラフトは鍵の解決方法を義務付けない。Referenced Token の鍵の再利用、または Status Issuer の証明書に新しい拡張鍵用途の OID を持たせた証明書チェーンを説明している（Section 10、11.3）。
  - 復号の誤りは誤った状態を生む。ビットは最下位から最上位の順、バイトは自然な順で添字付けされ、実装はテストベクターで確認すべきである（SHOULD）（Section 11.1、Appendix C）。
  - `exp` と `ttl` は発行者が制御でき、クライアントに特定の URL へ過剰にアクセスさせるために悪用されうる。クライアントは両方の値に上限・下限を設けるべきである（SHOULD）（Section 11.5）。リダイレクトの扱いは [RFC9110] の Section 15.4 に従う（Section 11.4）。
  - `uri` と `idx` を保存するリライングパーティは、トークンの有効性のプロファイルを作成できる（Section 12.3）。部外者は、公開リストと履歴の問い合わせから、発行数や失効率を推測できる（Section 12.4）。
  - 悪意のある発行者は、トークンごとに 1 つのリストを作るか、トークンごとに固有の URI を使うことで herd privacy を破れる。多数のトークンを見る Relying Party はそれを検出できる（Section 12.2）。
- プロトコルフローへの影響:
  - 検証の順序は固定されている。Status List に関する処理の前に Referenced Token を検証し、Referenced Token が無効なら、ユースケースが要求しない限り状態を取得しない（Section 8.3）。
  - 添字がリストの範囲外である場合、Referenced Token は拒否しなければならない（MUST）。それ以外の検査が失敗した場合、ドラフトは状態について何も言えず、トークンは拒否すべきである（SHOULD）としている（Section 8.3）。
  - `exp` により期限切れと評価されるトークンは、リストが VALID でも期限切れのままである（Section 7.1、8.3）。
  - キャッシュ関連の HTTP ヘッダーがある場合は、`exp` と `ttl` が優先される（Section 8.2）。3 つのキャッシュ方式は Section 13.7 にある。
  - 履歴の解決は `time` クエリパラメータを追加する。静的ホスティングがこのパラメータを無視しうるため、クライアントは、`iat` と `exp` が要求した時刻を含まない応答を拒否しなければならない（MUST）（Section 8.4）。
  - Status Type はトークンごとに 1 つの値である。複数ビットの場合も値全体が 1 つの状態であり、意味が合う場合は登録済みの値を使わなければならない（MUST）（Section 7、7.1）。
- 相互運用上の懸念:
  - ドラフトは、リストと Referenced Token で同じトークン形式を使うことを求めておらず、選択はエコシステムのプロファイルで固定されることを想定している（Section 13.9）。
  - `aggregation_uri` は、JSON では "for this type of Referenced Token or Issuer"、CBOR では "for this type of Referenced Token" と説明されている（Section 4.2、4.3）。
  - ドラフトは `status_list` を、`status` クレームのメンバー（Section 6）としても、Status List Token のクレーム（Section 5）としても使っている。JWT と CWT のクレーム登録では、それぞれ異なる仕様のセクションが挙げられている（Section 14.1.1、14.3.1）。
  - Status Type の値 `0x03` と `0x0C` から `0x0F` はアプリケーション固有である。レジストリには `APPLICATION_SPECIFIC` が 2 回載っており、Section 7.1 はそれ以外の値は登録のために予約されているとしている（Section 7.1、14.5.2）。
  - CWT 形式は CWT タグを付けてはならない（MUST NOT）が、タグ付きの `COSE_Sign1`（18）または `COSE_Mac0`（17）でなければならない。そのため、デコーダーは CWT タグのないタグ付き COSE メッセージを受け入れる必要がある（Section 5.2）。

## 未解決の問い

- リストがトークンごとにちょうど 1 つの状態を保持し、設計目標が複数の状態を除外している設計に（Section 1.3、7）、トークンごとの複数の状態や複数添字によるグループ状態をどう組み込むか。投入された資料には提案の本文がないため、これは手がかりにとどまる。
- リンク可能性: `uri` と `idx` の組は追跡可能である（Section 12.5）。緩和策は、バッチ発行、新しいエントリーを伴う再発行、ランダムな添字、ダミーのエントリーである（Section 12.5.1、13.2）。バッチ単位の失効はバッチの所属を明かしうる。また、ドラフトは、この方法が発行者による追跡可能性を防がないと述べている（Section 13.2）。
- 範囲外の添字は MUST による拒否だが、他の検査の失敗は SHOULD による拒否である。ドラフトは、取得に失敗した後、たとえばオフラインで、検証者がいつ受け入れてよいかを述べていない（Section 8.3）。
- VALID と INVALID を超える Status Type は情報を漏らし、ドラフトは代わりに失効と再発行を検討することを勧めている（Section 12.8）。どのアプリケーションが `SUSPENDED` を使うべきかは述べていない。
- いくつかの値は IANA による割り当てが未了である。CWT のクレームキー、CoAP Content-Format ID、OID の枝である（Section 14.3.1、14.8、14.9）。
- `exp` と `ttl` の妥当な範囲は、各エコシステムに委ねられている（Section 11.5、13.7）。
- コンテントネゴシエーション以外に、あるエコシステムがどの形式（JWT または CWT）を使うかをリライングパーティがどう知るかは、ドラフトに書かれていない（Section 8.1、13.9）。

## 実験

- [ ] Lab 1: ビット数 1、2、4、8 について Section 4.1 の詰め込みと ZLIB 圧縮を実装し、出力を Section 4.1 の 16 進値および Appendix C のテストベクターと照合する。Section 11.1 の最下位ビット優先の順序を含める。
- [ ] Lab 2: スタブの Status Provider に対して、Section 8.3 に従う検証者を作る。状態が VALID で期限切れの Referenced Token、`uri` と異なる `sub`、範囲外の `idx`、期限切れの Status List Token、`ttl` による再取得を試験する。
- [ ] Lab 3: `?time=` を無視する静的ファイルを配信し、検証者が Section 8.4 に従って応答を拒否することを確認する。次に、Appendix B のリストサイズが、失効率や、ランダムな添字と連番の添字によってどう変わるかを測定する。

## 出典

- [Datatracker 上の draft-ietf-oauth-status-list-21](https://datatracker.ietf.org/doc/draft-ietf-oauth-status-list/21/)
- [ドラフトのソースリポジトリと課題トラッカー](https://github.com/oauth-wg/draft-ietf-oauth-status-list)
- [-20 から -21 への差分](https://datatracker.ietf.org/doc/draft-ietf-oauth-status-list/21/)（`diff.txt` として投入）
