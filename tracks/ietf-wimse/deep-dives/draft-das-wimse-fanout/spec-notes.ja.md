# Spec Notes

## References

ドラフトは参考文献（informative）のみを挙げている（Section 26）。

- [AGENT-DELEGATION-CHAIN]: Asor, "Verifiable Attenuated Delegation for AI Agent Chains", draft-asor-wimse-agent-delegation-chain-03, 2026 年 10 月。
- [AI-AGENT-AUTH]: Kasselman, "AI Agent Authentication and Authorization", draft-klrc-aiagent-auth-03, 2026 年 7 月。
- [OAUTH-DELEGATION-CHAIN]: Liu, "Delegation Chain for OAuth 2.0", draft-liu-oauth-chain-delegation-00, 2026 年 6 月。
- [RFC8693]: Jones, "OAuth 2.0 Token Exchange", RFC 8693, 2020 年 1 月。
- [SPT-TXN]: Coetzee, "Transaction-Bound Authorization Tokens for Software and AI Agents", draft-coetzee-oauth-spt-txn-tokens-03, 2026 年 7 月。

規範的参照（normative references）はない。本文は、参照として挙げずに RFC 7519、RFC 7800、RFC 8392、RFC 8610、RFC 8785、RFC 8949、RFC 9052、RFC 9162、RFC 9334、RFC 9396、RFC 9449、RFC 9711（Section 17、Section 19.7）と、macaroons、Biscuit、UCAN、SPIFFE、Envoy の外部認可、MCP、A2A（Section 4）にも言及している。Section 19.7 は RFC 5869 と RFC 4082 も挙げているが、委任の上限に関する本文では他に使われていない。

## Key Changes

本版はリビジョン 00 であり、差分はない。ドラフトが導入するものは次のとおりである。

- 認可オブジェクトに載せる深さ上限 D、ノードごとのファンアウト上限 F、木全体の予算 B。派生した各トークンは深さと残り予算を持つ（Section 3.1、Section 7.1）。
- 強制点での原子的な操作。深さとファンアウトを確認し、親のカウンタと連鎖全体の予算を同時に減らし、循環を拒否する（Section 3.2）。
- 三つの設計。原子的カウンタによるオンライン委任（Section 7.3）、予算の分割（Section 7.4）、使用時の計数（Section 7.5）と、推奨される組み合わせ（Section 7.6）。
- 残りの max-depth、max-children、木全体の予算、exp、purpose、audience についての単調に狭める規則（Section 8）。
- 七つのバリエーション（深さのみ、ノードごとのファンアウト、木全体の予算、レート基準、寿命の短縮、コスト予算、人間による承認。Section 9）、worked example（Section 10）、競合と障害時の規則（Section 11）、テスト計画（Section 12）、ラボ手順（Section 14）。
- 共通部分の参照実装、脅威の表、運用手順、チェックリスト（Section 17 から 20）。各文書で繰り返されると説明されている。
- 特許審査官向けの検索の手引きと、関連する特許出願の一覧（Section 24、25）。ドラフトは、すべての出願が係属中で特許は付与されていないとしている。

## Impact Analysis

- Upstream: ドラフトは RFC 8693 のトークン交換に基づき、その入れ子の actor クレームを情報提供的なものだとしている（Section 1）。上記の三つの委任チェーンのドラフトと自らを比較している。また、循環検出のために SPIFFE ID などのワークロード識別子の完全性に依存する（Section 4、Section 21）。
- Downstream: 委任チェーン、ゲートウェイ、エージェントのランタイムの実装者は、追加のクレームを扱い、委任時に強い一貫性を持つカウンタストアを呼び出すことになる。ドラフトはオーバーヘッドの数値を示さず、ホットなルートでのカウンタ競合を主なスケーリング上の課題としている（Section 13）。
- Compatibility: クレーム名は仮のものであり、形式は例示である（Section 7、Section 7.7）。オフラインの attenuation 形式は範囲を狭められるが、予算を作れず、兄弟を数えない（Section 3.3、Section 13）。IANA の作業はない（Section 23）。Abstract と Section 22 の特許に関する記載は、技術内容とは別に査読者が考慮すべき事項である。
