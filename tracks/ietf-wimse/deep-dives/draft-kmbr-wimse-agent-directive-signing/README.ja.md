# Deep Dive: draft-kmbr-wimse-agent-directive-signing

> 一言で言うと: AI エージェントに与える静的な指示（システムプロンプト、ミッション、タスク仕様、承認）に CMS または JWS で署名し、LLM が内容を見る前にエージェントのランタイムが作成者、完全性、鮮度を検証できるようにするフレームワークである。

## 概要

エージェントは自然言語で書かれたディレクティブに基づいて行動する。本ドラフトは、そのようなディレクティブを非決定的なプログラムとみなし、コードやファームウェアと同様に出所を検証可能にすべきだと主張している（Section 1.1）。送信側の呼び出しに強いワークロード ID を持つエージェントであっても、偽造、改ざん、再送された指示に従えば被害を受ける。送信側の ID は、指示の出所について何も保証しないからである（Section 1.1）。そこで本ドラフトは既存の署名形式である CMS SignedData と JWS をプロファイル化し、新しい暗号方式は導入しない（Section 8）。署名サービスは、ディレクティブの正確なバイト列に対して Directive Digest を計算し、audience、発行時刻、コンテンツタイプなどのメタデータとともに署名する。エージェントのランタイムは、署名、ダイジェスト、鮮度、audience を検証してから、初めてディレクティブを LLM に渡す。検証に失敗した場合は全体を拒否する（Section 6.1、6.2）。対象は静的で、認可され、命令的な入力に限られる。対話的なチャットのターン、ツールの結果、LLM の出力は明示的に対象外である（Section 1.2）。

## 仕組み

```mermaid
sequenceDiagram
    participant Author as Directive author
    participant Signer as Signing service
    participant Transport as Transport and storage (untrusted)
    participant Verifier as Directive verifier (agent runtime)
    participant LLM as LLM and agent loop
    Author->>Signer: ディレクティブ本文、署名要求
    Signer->>Signer: Directive Digest を計算し署名対象属性とともに署名
    Signer->>Author: Signed Directive
    Author->>Transport: Signed Directive と署名者証明書
    Transport->>Verifier: Signed Directive とディレクティブのバイト列
    Verifier->>Verifier: エンベロープ、証明書パス、署名、鮮度、audience、失効
    Verifier->>LLM: ディレクティブ（全ステップ成功時のみ）
```

1. ディレクティブの作成者がディレクティブを作成し、署名サービスが必要な承認を取得する（Section 3.3）。
2. 署名サービスは、正規化を行わずにディレクティブのバイト列から Directive Digest を計算し、他の署名対象属性とともに署名する（Section 3.3、4.2）。
3. エンベロープは、分離署名の CMS SignedData か、JWS Compact Serialization の JWT のいずれかである。JWT のペイロードにはダイジェストを持つ `dir_hash` クレームが入り、ディレクティブは JWT と並べて無変更のまま運ぶ（Section 4.1）。
4. Signed Directive は信頼されないトランスポートおよびストレージ層を通る。ペイロードか署名のどちらかが変わると検証は失敗する（Section 3.3）。
5. エージェントのランタイムで、検証者は 6 つのステップを実行する。エンベロープの解析、署名者の証明書パスと `id-kp-codeSigning` EKU の検証、署名とダイジェストの検証、鮮度（`exp`、および設定された期間に対する `iat`）の確認、audience の確認、失効の確認である。リプレイ検出が設定されている場合は、リプレイ識別子も確認する（Section 6.1）。
6. すべてのステップに成功した場合に限り、ディレクティブがエージェントに渡される。失敗した場合は、データやコンテキストとしても LLM には一切渡さず、検証者は修復を試みてはならない（Section 6.2）。

## ユースケース

- 人間または組織上のロールが承認したミッションやタスク仕様を持つ自律タスクエージェントを起動する場合。署名が承認の記録になる（Section 1.2、3.1）。
- キュー、オブジェクトストア、イメージレジストリ、ボリュームマウントを経由してエージェントに配布されるシステムプロンプト、ツール許可リスト、ポリシーバンドルを保護する場合（Section 1.2、3.1）。
- 委任元のエージェントが検証可能な WIMSE ID を持つワークロードであり、委任するタスクに署名するエージェント間の引き継ぎ（Section 1.2、4.3）。
- 影響範囲の大きい操作に対する人間参加型の承認アーティファクト。複数の署名者、または署名サービスでの複数の承認者を任意に組み合わせる（Section 1.2、7）。
- 監査とフォレンジック。署名済みディレクティブを、必要に応じて RFC 3161 のタイムスタンプトークンとともに、認可された内容の証拠として保管する（Section 5.4、9.1）。

## なぜ今重要か

- **Trigger**: 本ドラフトは 2026 年 12 月 18 日付の新しい個人ドラフトで、意図するステータスは Informational である。エージェントへのディレクティブに JWS または CMS で署名することを提案している。
- **Source evidence**: 本ドラフトは `draft-ietf-wimse-aims` の補完として位置づけられ、バージョン -01 時点のセクション番号を引用している（Section 8.1）。著者は Python と C# の参照実装に言及している（Acknowledgments）。一方で、AIMS の作業とは直接調整されていないと本ドラフト自身が述べている（Section 8.1）。
- **Expected impact**: 採用されれば、WIMSE のエージェント関連の作業に、AIMS の送信側認証を補う受信側の制御が加わる。本ドラフト自身が述べる限界は、署名が証明するのは出所だけであり、ディレクティブが賢明または安全であることではない点である（Section 9.2）。

## 変更点

- Spec/document change summary: 本文書はリビジョン 00 であり、比較対象の前のリビジョンはない。本ドラフトは、Signed Directive モデル、2 つのエンベローププロファイル（CMS と JWS）、新しい JWT クレーム `dir_hash`、メディアタイプ `application/agent-directive+jwt`、2 つの CMS 署名属性（`id-aa-directiveAudience`、`id-aa-signatureExpiration`）、6 ステップの検証手順、複数署名のガイダンスを導入する（Section 4 から 7、11、Appendix C）。
- Compatibility or migration concerns: 検証はバイト単位で行われ、正規化の工程はない。そのため、経路上のエディタ、バージョン管理、コンテナビルド、キューはバイト列を保持しなければならない。保持できないトランスポートでは、そのディレクティブを運べない（Section 4.2）。また本ドラフトは AIMS バージョン -01 のセクション番号に依存しており、それらは変わりうると述べている（Section 8.1）。

## 技術分析

- Threat model implications: トランスポートおよびストレージ層は信頼されず、想定する攻撃者は、転送中または保管中のディレクティブを改変、差し替え、再送できる者である（Section 3.1、3.3、5.4）。本ドラフトは、署名鍵の侵害や悪用、正当な署名者による意味的に有害なディレクティブ、ツールの結果や取得コンテンツ経由の間接プロンプトインジェクション、機密性の喪失には対処しないと明記している（Section 9.2）。また、ホモグリフ、不可視の Unicode タグ文字、双方向オーバーライドといった作成時の攻撃を述べ、その緩和は検証者ではなく署名パイプラインの責務としている（Section 9.5）。アルゴリズム置換には、明示的な許可リスト、`none` の拒否、RFC 6211、RFC 8933、RFC 9864 のアルゴリズム保護で対処する（Section 5.1、9.6）。
- Protocol flow implications: 検証は LLM 呼び出しにできるだけ近い位置で行わなければならず、多層防御として上流で繰り返してもよい（Section 3.2）。検証は、AIMS におけるエージェントの資格情報の発行と、Mission の認可要件への変換より前に行わなければならない（Section 8.1）。鮮度は `exp` と、検証者が設定する `iat` に対する任意の期間で判定する。期間の目安は、秒から時間までの例示にとどまる（Section 6.3）。
- Interop concerns: 実装は分離署名の CMS SignedData に対応しなければならず、JWS には対応すべきである（Section 4.1）。ES384 は必須、ML-DSA は推奨、RSA は非推奨である（Section 5.1）。署名者の証明書は `id-kp-codeSigning` EKU を持ち、検証者に設定されたトラストアンカーに連なる必要がある（Section 5.2、6.1）。テキストは UAX #15 に従って正規化した UTF-8 とすべきだが、検証者は正規化を行わないため、正規化は署名側の責務である（Section 4.2）。リプレイ検出は任意であり、十分に機能させるには検証者間で状態の共有が必要になる（Section 6.1、6.3）。

## 未解決の論点

- 最小限の適合エンベロープは、複数の箇所を突き合わせないと決まらない。Section 4.3 は列挙した属性について「SHOULD appear」かつ「MUST appear in some cases」と述べる。ダイジェストと audience は常に MUST であり、JWT では `iss` と `typ` も MUST である。コンテンツタイプは、複数のコンテンツタイプを処理する実装で MUST となる。発行時刻は、鮮度を強制する場合、または攻撃者による再送が攻撃経路になりうる場合に MUST となる（Section 4.3、5.4）。
- 「ローカルポリシーによる」ワイルドカード audience の一致には構文の定義がなく、2 つの検証者が `aud` の値の一致について異なる判断をしうる（Section 4.3、8.1）。
- 検証ステップが挙げるのは JWT のクレーム名（`exp`、`iat`、`aud`）だけである。CMS で対応する `id-aa-signatureExpiration`、`signing-time`、`id-aa-directiveAudience` は Section 4.3 と 4.4 で定義され、2 つの時刻についてはそこからステップ 4 を参照している。具体例は JWT のもの（Appendix A）しかなく、CMS の実装者が照合できる例はない（Section 6.1）。
- CMS のリプレイ識別子は「DER エンコードされた signedAttrs のハッシュ」だが、ハッシュアルゴリズムは本文に示されていない（Section 4.4）。
- 複数の Signed Directive が届く場合に、検証者がディレクティブのバイト列を取得して正しい署名に結び付ける方法、および分離 CMS 署名や JWT をディレクティブと対応付ける方法は、トランスポートに委ねられている（Section 4.1、4.2）。
- 複数署名のポリシー言語、ディレクティブのクラスごとに必要な署名者の集合、各署名者の認可範囲は、すべて対象外である（Section 7、9.2）。
- `iss` に X.509 の subject DN または SAN URI を使い、証明書との一致を求める場合、たとえば DN の文字列表現などの比較方法が未定義である（Section 4.3）。
- JWS のタイムスタンプトークンは、署名オクテットに対して計算し別途送るとされているが、運搬方法は定義されていない（Section 5.4）。
- 短命な証明書の失効確認はローカルポリシーに委ねられており、確認を行うかどうかが検証者ごとに異なりうる（Section 6.1）。

## 実験

- [ ] Lab 1: Markdown のディレクティブに Appendix A の JWT（ES384、`typ` が `agent-directive+jwt`、SHA-256 の `dir_hash`）として署名し、Section 6.1 の 6 ステップで検証する。1 バイトの反転、改行コードの変更、別の正規化形式への再エンコード、末尾の改行の削除をそれぞれ行い、いずれも拒否されることを記録する。
- [ ] Lab 2: 対応する分離署名の CMS SignedData（`id-data`、署名属性、`id-aa-directiveAudience`、`id-aa-signatureExpiration`）を作成し、`id-kp-codeSigning` を持たない証明書を含む同一の入力群を、独立した 2 つのライブラリが同じように受理および拒否するか確認する。
- [ ] Lab 3: 鮮度とリプレイを検証する。`iat` と `exp` を付けて署名し、検証者の期間設定とクロックのずれを変える。同じ `jti` を 2 つの検証者に再送し、リプレイ状態を共有する場合としない場合の結果を Section 6.1 と 6.3 に照らして比較する。

## 出典

- <https://datatracker.ietf.org/doc/draft-kmbr-wimse-agent-directive-signing/00/>
