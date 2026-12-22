# 仕様ノート

## 参考文献

ドラフトに列挙された規範的参考文献（Section 12.1）: FIPS 204、RFC 2119、RFC 2634、RFC 3161、RFC 3629、RFC 5280、RFC 5652、RFC 5912、RFC 6211、RFC 6920、RFC 6960、RFC 7515、RFC 7518、RFC 7519、RFC 8174、RFC 8417、RFC 8725、RFC 8933、RFC 9864、RFC 9881、RFC 9882、RFC 9964、UAX #15。

ドラフトに列挙された参考情報としての参考文献（Section 12.2）: Apple CMSSignedAttributes、FIPS 140-3、`draft-housley-lamps-rfc3161-update-03`、`draft-mcguinness-oauth-mission-02`、`draft-ietf-wimse-aims-01`、`draft-ietf-wimse-arch-09`、`draft-ietf-wimse-http-signature-09`、`draft-ietf-wimse-identifier-04`、`draft-ietf-wimse-workload-creds-03`、Keyfactor のホワイトペーパー、MCP、"The Mission Shaping Problem"、RFC 4108、RFC 5485、RFC 9421、RFC 9995、OpenID Shared Signals Framework 1.0。

## 主な変更

本文書はリビジョン 00 であり、以前のリビジョンはない。本ドラフトは次を導入する。

- 2 種類のエンベロープを持つ Signed Directive モデル。CMS SignedData（分離署名、`eContentType` は `id-data`、`signedAttrs` が必須、実装必須）と、JWS Compact Serialization の JWT（実装すべき）である（Section 4.1）。
- 検証時に正規化を行わないバイト単位のディレクティブ検証と、CMS の `message-digest` 属性または JWT の `dir_hash` クレームで運ぶ Directive Digest（Section 4.2、4.3）。
- 必須または条件付きで必須の属性: 署名者、アルゴリズム、ダイジェスト、audience、発行時刻、コンテンツタイプ、JWT の `typ` である `agent-directive+jwt`。任意の属性: リプレイ識別子、有効期限、subject、X.509 チェーンまたはサムプリント、相関識別子（`txn`）（Section 4.3、4.4）。
- アルゴリズム要件: ES384 は必須、ML-DSA は推奨（少なくとも ML-DSA-65）、RSA は非推奨、ダイジェストには SHA-256 に対応し、`none`、許可リストにないアルゴリズム、適合しないポリモーフィックなアルゴリズムは拒否する（Section 5.1）。
- 署名者を `id-kp-codeSigning` EKU を持つ X.509 証明書に結び付けることと、HSM に鍵を置く集中型署名サービスの推奨（Section 5.2、5.3）。
- 6 ステップの検証手順、任意のリプレイ確認、厳格な失敗時の扱い、例示的な鮮度のガイダンス（Section 6.1 から 6.3）。
- 複数署名のプロファイル。複数の署名を求める代わりに、署名サービスで複数の承認者を求めることを推奨している（Section 7）。
- IANA への要求: JWT クレーム `dir_hash`、メディアタイプ `application/agent-directive+jwt`、2 つの S/MIME 属性識別子（`id-aa-directiveAudience`、`id-aa-signatureExpiration`）、モジュール識別子（Section 11、Appendix C）。

## 影響分析

- Upstream: CMS、JWS、JWT、コード署名 EKU を含む X.509 PKI（RFC 5280）、ML-DSA 関連仕様（RFC 9881、RFC 9882、RFC 9964）、JWS のアルゴリズム保護のための RFC 9864、WIMSE の識別子と資格情報（`draft-ietf-wimse-identifier`、`draft-ietf-wimse-workload-creds`）に依存する。AIMS のセクション番号はバージョン -01 時点のものを引用しており、変わりうると述べている（Section 8.1）。
- Downstream: エージェントのランタイムには LLM 呼び出し位置の前にディレクティブ検証者が必要となり、署名サービスには承認ワークフロー付きでディレクティブ署名を発行する機能が必要となる。監査ログには、検証済みのディレクティブを態勢評価の記録として残し、リプレイ識別子またはダイジェストを相関識別子とする必要がある（Section 3.2、5.3、8.1）。実装による採用状況について、Acknowledgments に記された参照実装以外の情報は本ドラフトにない。
- Compatibility: 本ドラフトは新しい CMS 属性、新しい JWT クレーム、新しいメディアタイプを追加し、いずれも IANA の割り当て待ちである（Section 11）。バイト単位の扱いのため、トランスポート経路上でバイト列を書き換えるツールがあれば検証が壊れる（Section 4.2）。HTTP Message Signatures と WIMSE の HTTP 署名プロファイルはトランスポートに重ねてもよいが、ディレクティブ署名の代わりにはならない（Section 4.1）。
