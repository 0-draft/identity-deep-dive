# 仕様ノート

## 参考文献

Section 16.1 に挙げられている規範的参考文献:

- [CORS]（WHATWG Fetch Living Standard）
- [RFC1950]、[RFC1951]（ZLIB と DEFLATE）
- [RFC2046]、[RFC6838]（メディアタイプ）
- [RFC2119]、[RFC8174]（キーワード）
- [RFC3986]（URI）
- [RFC5280]（X.509 と拡張鍵用途）
- [RFC7515]（JWS）
- [RFC7519]（JWT）
- [RFC8126]（IANA に関する考慮事項）
- [RFC8259]（JSON）
- [RFC8392]（CWT）
- [RFC8725]（JWT のベストカレントプラクティス）
- [RFC8949]（CBOR）
- [RFC9052]（COSE）
- [RFC9110]（HTTP セマンティクス）
- [RFC9596]（COSE の `typ` ヘッダーパラメータ）
- [X.680]、[X.690]（ASN.1）

Section 16.2 に挙げられている参考情報となる文献:

- [I-D.ietf-oauth-sd-jwt-vc]（draft-ietf-oauth-sd-jwt-vc-16。現在の版は -28）
- [I-D.ietf-spice-sd-cwt]（draft-ietf-spice-sd-cwt-08。現在の版は -09）
- [IANA.Core.Params]、[IANA.CWT]、[IANA.JWT]、[IANA.MediaTypes]、[IANA.OAuth.Params]
- [ISO.mdoc]（ISO/IEC 18013-5:2021）
- [RFC6749]、[RFC7662]、[RFC7800]、[RFC8414]、[RFC8610]、[RFC9458]、[RFC9562]、[RFC9901]
- [smith2020let]、[W3C.SL]

## 主な変更

- リビジョン -21（-20 から）: 編集上の変更のみ。Document History には "editorial fixes - line width of examples, types of code blocks etc." とある。
  - SD-JWT VC と SD-CWT への参考文献は `[I-D.ietf-oauth-sd-jwt-vc]` と `[I-D.ietf-spice-sd-cwt]` に名称が変わり、より新しいリビジョン（-16 と -08）を指すようになった。
  - Section 4.2、4.3、5.1、5.2、6.3 の例が整形し直され、2 つの CBOR の例では、それぞれ 1 行の注釈が `...` に置き換えられた。
  - Section 14.3.1 と 14.5.2 の IANA レジストリの一覧に、項目名の行が追加された。
  - 有効期限は 2026 年 12 月 23 日になった。
- リビジョン -20（Document History より）: IANA レジストリに関する要件を拡張。
- リビジョン -17 から -19（Document History より）: Referenced Token の検証がすでに失敗している場合は Status List の検証を行ってはならない（MUST NOT）（-17）、SD-JWT VC と SD-CWT への参照を追加（-18）、図を ASCII に戻し、ISO 18013-5 へのリンクを追加（-19）。
- リビジョン -16（Document History より）: 履歴の解決に関する HTTP ステータスコードとクエリの表現を変更し、リダイレクトに関する指針を強化し、範囲外の添字を MUST による拒否とした。

## 影響分析

- 上流: このドラフトは、JOSE と COSE（RFC7515、RFC9052）、JWT と CWT（RFC7519、RFC8392）、ZLIB と DEFLATE（RFC1950、RFC1951）、HTTP セマンティクス（RFC9110）、COSE の `typ` パラメータ（RFC9596）に基づく。`status` クレームでは RFC7800 の `cnf` の方式を使っている（Section 6.1）。また、自身が作成または拡張する IANA レジストリにも依存する。本文でまだ `TBD` となっている値は、IANA が 2026 年 6 月 12 日に登録している（Section 14.3.1、14.8、14.9）。
- 下流: ドラフトが挙げる Referenced Token の形式は、JWT、SD-JWT（RFC9901）、SD-JWT VC、CWT、SD-CWT、ISO mdoc である（Section 6.2、6.3）。認可サーバーは、RFC8414 のメタデータに `status_list_aggregation_endpoint` を公開するよう求められている（Section 9.1、14.6）。これらの仕様のどれがこのドラフトを使っているかは、ドラフトには書かれていない。SD-JWT VC -28（Section 2.2.2.3）は `status` を任意とし、`status_list` を使う場合は Status List Token を JWT 形式にするよう求めている。SD-CWT -09（Section 16.6）は、状態の確認は KBT の検証の後に行うべきだとしている。ISO mdoc はここでは確認していない。
- 互換性: リビジョン -21 は、-20 に対してワイヤーフォーマット、クレーム、キー、処理規則のいずれも変えていない。IANA は 2026 年 6 月 12 日に、CWT のクレームキーを要求どおり（65535 `status`、65533 `status_list`、65534 `ttl`）、CoAP Content-Format を 279、OID を 1.3.6.1.5.5.7.3.45 と 1.3.6.1.5.5.7.0.128 として登録した。要求値を実装に固定しているコードはレジストリと一致する。残る論点は、リストと Referenced Token の間での形式の混在で、ドラフトはエコシステムのプロファイルに委ねている（Section 13.9）。
