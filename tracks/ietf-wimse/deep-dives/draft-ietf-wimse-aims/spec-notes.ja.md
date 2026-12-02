# 仕様ノート

## 参照

-01 の Section 18.1 にある規範的参照のすべてを分類して記載し、Section 18.2 の参考情報の参照一件を加えた。

- WIMSE: WIMSE-ARCH (draft-ietf-wimse-arch-08)、WIMSE-CRED (draft-ietf-wimse-workload-creds-03)、WIMSE-HTTPSIG (draft-ietf-wimse-http-signature-08)、WIMSE-ID (draft-ietf-wimse-identifier-04)、WIMSE-WPT (draft-ietf-wimse-wpt-02)。
- SPIFFE: SPIFFE、SPIFFE-ID、SPIFFE-X509-SVID、SPIFFE-JWT-SVID、SPIFFE-WIT-SVID。
- OAuth の RFC: RFC 6749 (フレームワーク)、RFC 7523 (JWT によるクライアント認証とグラント)、RFC 7591 (動的クライアント登録)、RFC 7662 (イントロスペクション)、RFC 8414 (サーバーメタデータ)、RFC 8693 (トークン交換)、RFC 8705 (相互 TLS と証明書バインドトークン)、RFC 9068 (JWT アクセストークン)、RFC 9449 (DPoP)、RFC 9700 (セキュリティ BCP)、RFC 9728 (保護リソースメタデータ)。
- OAuth のドラフト: draft-ietf-oauth-identity-chaining-17、draft-ietf-oauth-identity-assertion-authz-grant-06、draft-ietf-oauth-transaction-tokens-11、draft-ietf-oauth-spiffe-client-auth-03、draft-ietf-oauth-client-id-metadata-document-02、draft-fletcher-transaction-token-chaining-profile-02。
- OpenID: SSF 1.0、CAEP 1.0、RISC 1.0、WISE プロファイル (draft 03)、CIBA Core 1.0、FAPI 2.0 Security Profile、OpenID Connect Discovery 1.0、AuthZEN Authorization API 1.0。
- その他: RFC 9421 (HTTP Message Signatures)、RFC 2119 と RFC 8174 (BCP 14)、MCP、A2A、ACP、AP2 (MCP は Section 10.8 で引用されている。A2A、ACP、AP2 は参照に挙がっているが、-01 と -00 の本文のどこでも引用されていない)。
- 参考情報: MissionShaping (Section 18.2)。

## 主な変更

- Section 6: 識別子のライフサイクルはクレデンシャルのライフサイクルとは別であり、退役した識別子を再割り当てしてはならず、記録は保持期間中は解釈可能であり続ける。
- Section 8: プロビジョニング時のポスチャ評価は要求時点のポスチャを確立せず、二つの方法として有効期間の短縮または Section 11 のイベントを挙げる。三つ目の項目としてデプロビジョニングが加わり、導入文は今も「typically includes two phases」のままである。
- Section 9.3 (新設): 長寿命セッションとストリームの認証と認可。
- Section 10.4 (新設): ポリシーベースのシステム、信頼ドメイン間で共通のポリシー言語は不要、外部の決定点には AuthZEN、最後の段落で RFC 8705 と DPoP による送信者制約付きトークン。以降の Section 10 の小節は番号が繰り下がり、Section 10.3 は Section 10.4 を参照するようになった。
- Section 10.6 (-00 では 10.5): スコープは提示されたトークンを超えず、各交換で認可サーバーまたはトランザクショントークンサービスが判断する。トランザクショントークンをトークン交換でアクセストークンの取得に使う文は「MAY be used」から「may be presented」に変わり、別の信頼ドメインについては Section 10.7 を参照する文が加わった (issue 126、2026 年 10 月 31 日の編集者のコメント)。
- Section 11: SSF のプロファイルとして、CAEP、RISC と並んで WISE が挙げられた。
- Section 4: Figure 1 に関するストリーミングの注記。Section 5、8: 「Agent Identity Management System」を AIMS という用語に置き換え。Section 12: 「within an AIMS implementation」を追加。
- Section 18.1 と Appendix A: 参照ラベルの改名 (CIBA、FAPI、OIDC.Discovery、AuthZEN-API)、複数の依存先の更新、DPoP と WISE の参照の追加。AuthZEN の参照は -00 にも `OpenIDConnect.AuthZEN` としてあり、-01 で Section 10.4 から引用されるようになった。

## 影響分析

- 上流: WIMSE のクレデンシャル、証明トークン、HTTP 署名、識別子の各ドラフト、SPIFFE の文書、OAuth 系の仕様、OpenID SSF とそのプロファイルに依存する。これらのドラフトは変わり得る。また、この文書はドラフトの WISE プロファイルを規範的に引用している。
- 下流: エージェント基盤やプロファイルは、構成要素のモデルとして AIMS を引用できる。WIMSE リストの監査担当者やレビュー担当者は Section 11、13 への追加を求めており、プルリクエスト 188 に提案文がある。2026 年 12 月 1 日に作成され、12 月 2 日時点ではマージされていない。
- 互換性: 新しいプロトコルも IANA 上の作業もない (Section 16)。Section 10.4 以降の番号が一つずつ移動し、参照ラベルも改名されたため、-00 の番号やラベルによる引用は更新が必要である。
