# Snow Packs 日本語版

**業界のアイデアを、ビジネスの先行スタートに。**

Snow Packs は、金融業界向けの Snowflake ユースケースをまとめたカタログです。各パックは、業務課題・合成データで動くサンプル・再利用できるコードをセットにしています。アイデア探しに眺めるもよし、サンプルを試すもよし、Cortex Code で自社環境に合わせて展開するもよし。

このリポジトリは [sfc-gh-ooral/snow-packs](https://github.com/sfc-gh-ooral/snow-packs) の**日本向けローカライズ版**です。カタログのタイトル・概要・スクリーンショット説明を日本語化し、各パックに「**日本での活用ポイント**」（日本の規制・商習慣への読み替え）を追加しています。

**[カタログを見る](https://sfc-gh-kmotokubota.github.io/snow-packs-jp/) · [原典（英語版）](https://sfc-gh-ooral.github.io/snow-packs/) · [パックを追加する](CONTRIBUTING.md)**

> **ご注意：** リンク先の各パック本体（アプリ画面・手順・合成データ）は英語で、米国の制度・ドル建てが前提です。日本のお客さま向けに見せる際は、各パック詳細の「日本での活用ポイント」を参考に、通貨・データ・用語・規制の読み替えを行ってください。「日本での活用ポイント」は参考情報であり、日本の法令・ガイドラインへの適合を保証するものではありません。

## 見る・試す・展開する

| 見る | 試す | 展開する |
| --- | --- | --- |
| 業務課題を理解し、完成形を見る。 | 合成データで、ローカルまたは自分のアカウントで試す。各コンポーネントを支える機能を学ぶ。 | リポジトリをテンプレートにして自社データを接続し、Cortex Code で自社向けに調整する。 |

## カタログ

<!-- CATALOG:START -->
| パック | 業種 | 業務領域 | リンク |
| --- | --- | --- | --- |
| **KYC 口座開設審査ワークベンチ**<br>KYC Onboarding Workbench — 新規顧客の申込から審査判断までをコンプライアンス部門が一か所で完結できるよう支援。AIによる本人確認書類の読み取り、根拠を説明できるリスクスコア、あいまい一致によるウォッチリスト照合、監査に耐える判断履歴を提供。 | 銀行<br>Banking | コンプライアンス<br>Compliance | [パックを見る](https://sfc-gh-jacho.github.io/sfguide-kyc-onboarding-workbench/) · [試す](https://sfc-gh-jacho.github.io/sfguide-kyc-onboarding-workbench/try/) · [リポジトリ](https://github.com/sfc-gh-jacho/sfguide-kyc-onboarding-workbench) |
| **損害進展三角形（ロストライアングル）分析スイート**<br>Loss Triangle Suite — 損害進展の分析、保険セグメント間の比較、AIを活用したアクチュアリー向けQ&Aによる異常調査を通じて、責任準備金レビューの一貫性向上を支援。 | 保険<br>Insurance | 財務・経理<br>Finance | [パックを見る](https://sfc-gh-ooral.github.io/sfguide-loss-triangle-analysis/) · [試す](https://sfc-gh-ooral.github.io/sfguide-loss-triangle-analysis/try/) · [リポジトリ](https://github.com/sfc-gh-ooral/sfguide-loss-triangle-analysis) |
| **問い合わせ要因（コンタクトドライバー）分析**<br>Contact Driver Analytics — 通話の問い合わせ要因、感情の推移、通話記録から得られるインサイトを一つの画面でつなげ、再問い合わせやエスカレーションの削減機会の発見を支援。 | 金融横断<br>Financial Services | 業務・オペレーション<br>Operations | [パックを見る](https://sfc-gh-ooral.github.io/sfguide-contact-driver-analytics/) · [試す](https://sfc-gh-ooral.github.io/sfguide-contact-driver-analytics/try/) · [リポジトリ](https://github.com/sfc-gh-ooral/sfguide-contact-driver-analytics) |
| **保険営業パフォーマンス・エージェント**<br>Insurance Sales Performance Agent — 保険営業チームが、損害率・代理店実績・市場シェアを、普段使っているレポートと並べて平易な言葉で説明できるよう支援。 | 保険<br>Insurance | 営業・マーケティング<br>Sales | [パックを見る](https://sfc-gh-ooral.github.io/sfguide-insurance-sales-agent/) · [試す](https://sfc-gh-ooral.github.io/sfguide-insurance-sales-agent/try/) · [リポジトリ](https://github.com/sfc-gh-ooral/sfguide-insurance-sales-agent) |
| **Time Travel による規制報告の監査対応**<br>Regulatory Reporting with Time Travel — バックアップを復元することなく、提出日時点での報告内容、その後の変更点、変更者を規制当局に正確に示すことを支援。 | 銀行<br>Banking | コンプライアンス<br>Compliance | [パックを見る](https://sfc-gh-jacho.github.io/sfguide-regulatory-audit-time-travel/) · [リポジトリ](https://github.com/sfc-gh-jacho/sfguide-regulatory-audit-time-travel) |
| **信用リスクモデル・スタジオ**<br>Credit Risk Model Studio — 個人向け融資のリスク管理チームが、データをローカルPCに移すことなく Snowflake 上でデフォルトモデルを構築・検証・モニタリングし、早期警戒シグナルに基づいて対応することを支援。 | 銀行<br>Banking | リスク管理<br>Risk | [パックを見る](https://sfc-gh-ooral.github.io/sfguide-credit-risk-model-studio/) · [試す](https://sfc-gh-ooral.github.io/sfguide-credit-risk-model-studio/try/) · [リポジトリ](https://github.com/sfc-gh-ooral/sfguide-credit-risk-model-studio) |
| **人材インテリジェンス（ピープルアナリティクス）**<br>Workforce Intelligence — 人員数、離職リスク、給与の公平性について、HRビジネスパートナーにガバナンスの効いた平易な回答を提供し、機微な項目はロールに応じてマスキング。 | 金融横断<br>Financial Services | 人事<br>Human Resources | [パックを見る](https://sfc-gh-ooral.github.io/sfguide-workforce-intelligence/) · [試す](https://sfc-gh-ooral.github.io/sfguide-workforce-intelligence/try/) · [リポジトリ](https://github.com/sfc-gh-ooral/sfguide-workforce-intelligence) |
| **AML 取引モニタリング**<br>AML Transaction Monitoring — 取引データから、分割取引（ストラクチャリング）、短期間での資金移動、資金集約口座（ファンネル口座）、高リスク地域を調査担当者が発見できるよう支援。リスクスコア付きのアラートキューと、各アラートの案件要約ドラフトを提供。 | 銀行<br>Banking | コンプライアンス<br>Compliance | [パックを見る](https://sfc-gh-jacho.github.io/sfguide-aml-transaction-monitoring/) · [リポジトリ](https://github.com/sfc-gh-jacho/sfguide-aml-transaction-monitoring) |
| **クレジットカード不正検知アナリスト・コンソール**<br>Card Fraud Analyst Console — 到着時点での決済スコアリング、説明可能なアラートキュー、AIによる案件ブリーフィング、不正の捕捉と正常顧客の拒否のバランスをとる閾値設定により、盗難カードによる不正利用をリアルタイムに阻止できるよう不正対策チームを支援。 | 決済・カード<br>Payments | リスク管理<br>Risk | [パックを見る](https://sfc-gh-jacho.github.io/sfguide-card-fraud-console/) · [試す](https://sfc-gh-jacho.github.io/sfguide-card-fraud-console/try/) · [リポジトリ](https://github.com/sfc-gh-jacho/sfguide-card-fraud-console) |
| **保険金請求受付・トリアージ・アシスタント**<br>Claims Intake and Triage Assistant — 事故受付（FNOL）のメール、申請書、写真、修理見積書を構造化・トリアージ済みの請求案件に変換し、すべての損害査定担当者にAIによる要約を提供することで、保険金支払部門を支援。 | 保険<br>Insurance | 保険金支払<br>Claims | [パックを見る](https://sfc-gh-ooral.github.io/sfguide-claims-intake-assistant/) · [試す](https://sfc-gh-ooral.github.io/sfguide-claims-intake-assistant/try/) · [リポジトリ](https://github.com/sfc-gh-ooral/sfguide-claims-intake-assistant) |
| **企業保険 引受申込インテリジェンス**<br>Underwriting Submission Intelligence — ブローカーからの引受申込書類の抽出、引受方針（アペタイト）と書類の充足性の確認、適合度の高いリスクの優先順位付けにより、企業保険のアンダーライターが申込の滞留を解消できるよう支援。 | 保険<br>Insurance | 引受審査<br>Underwriting | [パックを見る](https://sfc-gh-ooral.github.io/sfguide-underwriting-submission-intelligence/) · [試す](https://sfc-gh-ooral.github.io/sfguide-underwriting-submission-intelligence/try/) · [リポジトリ](https://github.com/sfc-gh-ooral/sfguide-underwriting-submission-intelligence) |
| **売買審査（不公正取引監視）**<br>Trade Surveillance — 1日分の注文から、仮装売買（ウォッシュトレード）、見せ玉（スプーフィング）、フロントランニング、終値関与を検出し、すべてのアラートに平易な言葉による説明を付与。 | 証券・市場<br>Capital Markets | コンプライアンス<br>Compliance | [パックを見る](https://sfc-gh-jacho.github.io/sfguide-trade-surveillance/) · [リポジトリ](https://github.com/sfc-gh-jacho/sfguide-trade-surveillance) |
| **顧客データのアクセス権限管理**<br>Client Data Entitlements — 1つのウェルスマネジメント用データセットを、アドバイザー、支店長、コンプライアンス部門、外部リサーチパートナーに提供することを支援。各利用者のアクセス制御はデータそのものに適用される。 | ウェルスマネジメント<br>Wealth Management | コンプライアンス<br>Compliance | [パックを見る](https://sfc-gh-jacho.github.io/sfguide-fsi-client-entitlements/) · [リポジトリ](https://github.com/sfc-gh-jacho/sfguide-fsi-client-entitlements) |
| **規制Q&Aデスク（MCP）**<br>Regulatory Q&A Desk — Snowflake-managed MCP サーバーを通じて、コンプライアンス部門が社内規程と規制を照合することを支援。出典付き回答、AIによるギャップ判定、統制テスト用の質問、担当者が承認する是正チケットを提供し、すべて呼び出し元のロールに基づき統制される。 | 銀行<br>Banking | コンプライアンス<br>Compliance | [パックを見る](https://sfc-gh-jacho.github.io/sfguide-regulatory-qa-mcp/) · [試す](https://sfc-gh-jacho.github.io/sfguide-regulatory-qa-mcp/try/) · [リポジトリ](https://github.com/sfc-gh-jacho/sfguide-regulatory-qa-mcp) |
| **ウェルスアドバイザー・アシスタント**<br>Wealth Advisor Assistant — アドバイザーが優先度順のネクスト・ベスト・アクション（NBA）で1日を始め、顧客面談の準備を行い、自分の担当顧客のみを参照するAIコーチに質問できるよう支援。 | ウェルスマネジメント<br>Wealth Management | アドバイザリー<br>Advisory | [パックを見る](https://sfc-gh-ooral.github.io/sfguide-wealth-advisor-assistant/) · [試す](https://sfc-gh-ooral.github.io/sfguide-wealth-advisor-assistant/try/) · [リポジトリ](https://github.com/sfc-gh-ooral/sfguide-wealth-advisor-assistant) |
| **サイバーリスク・コパイロット**<br>Cyber Risk Copilot — セキュリティ責任者や統制オーナーが、サイバー態勢、エクスポージャー、責任者、是正状況について平易な言葉で質問できるよう支援。回答は統制されたデータと出典付きのポリシー文書に基づく。 | 金融横断<br>Financial Services | リスク管理<br>Risk | [パックを見る](https://sfc-gh-siprasad.github.io/sfguide-cyber-risk-copilot/) · [試す](https://sfc-gh-siprasad.github.io/sfguide-cyber-risk-copilot/try/) · [リポジトリ](https://github.com/sfc-gh-siprasad/sfguide-cyber-risk-copilot) |
| **サイバー脆弱性是正の優先順位付け**<br>Cyber Remediation Prioritization — 脆弱性是正チームが何から対処すべきか判断できるよう支援。重大度、悪用可能性、露出度、業務上の重要度、期限の切迫度を組み合わせた説明可能なリスクスコアで未対応の検出事項を順位付けし、利用可能な工数に基づいて1週間の作業を計画する。 | 銀行<br>Banking | リスク管理<br>Risk | [パックを見る](https://sfc-gh-siprasad.github.io/sfguide-cyber-remediation-prioritization/) · [試す](https://sfc-gh-siprasad.github.io/sfguide-cyber-remediation-prioritization/try/) · [リポジトリ](https://github.com/sfc-gh-siprasad/sfguide-cyber-remediation-prioritization) |
| **オートローン ポートフォリオ分析**<br>Auto Finance Portfolio Analytics — 自動車ローン部門が延滞とビンテージ別損失を早期に把握し、遷移（ロール）リスクに基づいて督促を行い、販売店ごとの初回支払不履行を検知できるよう支援。すべて1つの統制されたセマンティックレイヤー上で実現。 | 銀行<br>Banking | リスク管理<br>Risk | [パックを見る](https://sfc-gh-ooral.github.io/sfguide-auto-finance-portfolio-analytics/) · [試す](https://sfc-gh-ooral.github.io/sfguide-auto-finance-portfolio-analytics/try/) · [リポジトリ](https://github.com/sfc-gh-ooral/sfguide-auto-finance-portfolio-analytics) |
| **アカウント乗っ取り検知**<br>Account Takeover Detection — 不正調査担当者がサイバー起因のアカウント乗っ取りを発見できるよう支援。本人認証、セッション、取引のイベントを結合し、認証情報の変更、新規振込先の登録、短時間での送金など説明可能な6つのパターンを検知して、各事案をイベント順に確認し、要約の下書きを作成する。 | 銀行<br>Banking | コンプライアンス<br>Compliance | [パックを見る](https://sfc-gh-siprasad.github.io/sfguide-account-takeover-detection/) · [試す](https://sfc-gh-siprasad.github.io/sfguide-account-takeover-detection/try/) · [リポジトリ](https://github.com/sfc-gh-siprasad/sfguide-account-takeover-detection) |
| **検証付き銀行リサーチ**<br>Verified Bank Research — 米国の銀行とその比較対象行について、根拠に基づく1ページのリサーチノート作成を支援。エージェントは統制された FFIEC/FDIC のコールレポートデータのみを引用でき、検証機能が根拠のない主張や曖昧な主張を指摘する。 | 銀行<br>Banking | 財務・経理<br>Finance | [パックを見る](https://sfc-gh-jsoliz.github.io/sfguide-verified-bank-research/) · [試す](https://sfc-gh-jsoliz.github.io/sfguide-verified-bank-research/try/) · [リポジトリ](https://github.com/sfc-gh-jsoliz/sfguide-verified-bank-research) |
| **クロスボーダー送金・FX分析**<br>Cross-Border & FX — 通貨ペア別の取扱高、FXマージン、損益など、国際送金コリドーの実績分析を支援。根拠に基づく検証済みの要約を提供。サンプルは合成FXデータを同梱しており、本番利用には有償のFXデータフィードとの接続が必要。 | 決済・カード<br>Payments | 財務・経理<br>Finance | [パックを見る](https://sfc-gh-jsoliz.github.io/sfguide-cross-border-fx/) · [試す](https://sfc-gh-jsoliz.github.io/sfguide-cross-border-fx/try/) · [リポジトリ](https://github.com/sfc-gh-jsoliz/sfguide-cross-border-fx) |
| **チャージバック・紛争分析**<br>Chargeback & Dispute Intelligence — 年末商戦期のチャージバック急増を理由コードと国際ブランド別に説明し、フレンドリー詐欺と勝訴率を定量化することを支援。社内の紛争データを実在する CFPB の消費者苦情ベンチマークと照合し、是正の優先順位付けを行う。 | 決済・カード<br>Payments | リスク管理<br>Risk | [パックを見る](https://sfc-gh-jsoliz.github.io/sfguide-dispute-intelligence/) · [試す](https://sfc-gh-jsoliz.github.io/sfguide-dispute-intelligence/try/) · [リポジトリ](https://github.com/sfc-gh-jsoliz/sfguide-dispute-intelligence) |
| **マクロストレステスト**<br>Macro Stress Testing — 年末商戦期の決済取扱高とポートフォリオの健全性が、CPI、失業率、FF金利、消費者マインドといったマクロ環境とどう連動するかを定量化することを支援。承認率、延滞、償却に対するWhat-ifストレスシナリオを実行できる。 | 決済・カード<br>Payments | リスク管理<br>Risk | [パックを見る](https://sfc-gh-jsoliz.github.io/sfguide-macro-stress-testing/) · [試す](https://sfc-gh-jsoliz.github.io/sfguide-macro-stress-testing/try/) · [リポジトリ](https://github.com/sfc-gh-jsoliz/sfguide-macro-stress-testing) |
| **市場シェア・業種別ベンチマーク**<br>Market Share & Vertical Benchmarking — 決済代行事業者の加盟店業種別の取扱高を、実在する米国国勢調査局の小売売上高データと比較し、どの業種でシェアを伸ばしているか、または失っているかをベーシスポイント単位で把握することを支援。根拠に基づくノートと、根拠のない主張を拒否する検証機能を備える。 | 決済・カード<br>Payments | 営業・マーケティング<br>Sales | [パックを見る](https://sfc-gh-jsoliz.github.io/sfguide-market-share-benchmarking/) · [試す](https://sfc-gh-jsoliz.github.io/sfguide-market-share-benchmarking/try/) · [リポジトリ](https://github.com/sfc-gh-jsoliz/sfguide-market-share-benchmarking) |
| **加盟店離反の早期警戒**<br>Merchant Attrition Early-Warning — 離反リスクのある加盟店を、離脱前に早期発見することを支援。月次取扱高の減衰やネット収益維持率（NRR）のシグナルを、米国国勢調査（US Census）の実データに基づく業種別需要と照らし合わせて評価。優先順位付きの引き留めリストと、根拠に基づき検証済みのサマリーを提供。 | 決済・カード<br>Payments | 営業・マーケティング<br>Sales | [パックを見る](https://sfc-gh-jsoliz.github.io/sfguide-merchant-attrition/) · [試す](https://sfc-gh-jsoliz.github.io/sfguide-merchant-attrition/try/) · [リポジトリ](https://github.com/sfc-gh-jsoliz/sfguide-merchant-attrition) |
| **加盟店リスク評価・審査**<br>Merchant Risk & Underwriting — 新規加盟店申込のスコアリングと振り分けを支援。承認・否決・保証金（リザーブ）付き要確認の判断を推奨。各業種を米国CFPBの消費者苦情の実データに基づく苦情発生度と照合し、根拠のない主張はベリファイアがフラグ付け。 | 決済・カード<br>Payments | 引受審査<br>Underwriting | [パックを見る](https://sfc-gh-jsoliz.github.io/sfguide-merchant-risk/) · [試す](https://sfc-gh-jsoliz.github.io/sfguide-merchant-risk/try/) · [リポジトリ](https://github.com/sfc-gh-jsoliz/sfguide-merchant-risk) |
| **地域展開・出店エリア選定**<br>Geographic Expansion & Site Selection — 都市圏と加盟店業種を未開拓（ホワイトスペース）の機会でランク付けすることを支援。米国国勢調査の実データに基づく業種別需要とポートフォリオのカバー状況を組み合わせ、次に展開すべき地域を特定。根拠に基づき検証済みの推奨を提示。 | 決済・カード<br>Payments | 営業・マーケティング<br>Sales | [パックを見る](https://sfc-gh-jsoliz.github.io/sfguide-site-selection/) · [試す](https://sfc-gh-jsoliz.github.io/sfguide-site-selection/try/) · [リポジトリ](https://github.com/sfc-gh-jsoliz/sfguide-site-selection) |
| **アプリ並みの速度で顧客口座ビューを提供**<br>Client Account Views at App Speed — アドバイザー向け・顧客向けの口座ビューを分析データから直接提供することを支援。重複する業務用レポーティングデータベースを不要に。 | ウェルスマネジメント<br>Wealth Management | 業務・オペレーション<br>Operations | [パックを見る](https://sfc-gh-ooral.github.io/sfguide-client-account-views/) · [試す](https://sfc-gh-ooral.github.io/sfguide-client-account-views/try/) · [リポジトリ](https://github.com/sfc-gh-ooral/sfguide-client-account-views) |
| **エージェント間で一貫した回答**<br>One Answer Across Agents — 複数のAIエージェントが同じデータを扱う際に、一貫した回答を返せるよう支援。ビジネス上の定義をガバナンスされたSemantic Viewsに一度だけ定義し、あらゆる場所で再利用。 | 金融横断<br>Financial Services | 業務・オペレーション<br>Operations | [パックを見る](https://sfc-gh-ooral.github.io/sfguide-governed-context-layer/) · [試す](https://sfc-gh-ooral.github.io/sfguide-governed-context-layer/try/) · [リポジトリ](https://github.com/sfc-gh-ooral/sfguide-governed-context-layer) |
| **マーケットデータ探索エージェント**<br>Market Data Discovery Agent — リサーチ・データチームが、ライセンス契約済みのマーケットデータやリファレンスデータを自然言語で検索・理解・クエリできるよう支援。プロバイダーのデータ共有から直接利用し、パイプラインへの複製は不要。 | ウェルスマネジメント<br>Wealth Management | 投資<br>Investments | [パックを見る](https://sfc-gh-ooral.github.io/sfguide-market-data-discovery/) · [試す](https://sfc-gh-ooral.github.io/sfguide-market-data-discovery/try/) · [リポジトリ](https://github.com/sfc-gh-ooral/sfguide-market-data-discovery) |
| **継続的コントロールテスト**<br>Continuous Control Testing — リスク管理・監査チームが、サンプルではなく母集団全件をテストできるよう支援。AIアシスタントで例外をトリアージし、すべての実行結果について証跡を保持。 | 銀行<br>Banking | リスク管理<br>Risk | [パックを見る](https://sfc-gh-ooral.github.io/sfguide-continuous-control-testing/) · [試す](https://sfc-gh-ooral.github.io/sfguide-continuous-control-testing/try/) · [リポジトリ](https://github.com/sfc-gh-ooral/sfguide-continuous-control-testing) |
| **規制当局向け取引報告の検証**<br>Regulatory Trade Reporting Validation — ブローカーディーラーの報告チームが、提出前にエラーを検出し、帳簿と突合し、規制当局からのフィードバックに迅速に対応できるよう支援。対象はConsolidated Audit Trail（CAT）およびCustomer and Account Information System（CAIS）。 | 証券・市場<br>Capital Markets | コンプライアンス<br>Compliance | [パックを見る](https://sfc-gh-ooral.github.io/sfguide-trade-reporting-validation/) · [試す](https://sfc-gh-ooral.github.io/sfguide-trade-reporting-validation/try/) · [リポジトリ](https://github.com/sfc-gh-ooral/sfguide-trade-reporting-validation) |
| **苦情インテリジェンス**<br>Complaints Intelligence — 苦情対応チームが、チャネルを横断してすべての苦情を分類し、新たなコンダクトリスクのテーマを早期に発見し、適時の解決を証跡として示せるよう支援。 | 銀行<br>Banking | コンプライアンス<br>Compliance | [パックを見る](https://sfc-gh-ooral.github.io/sfguide-complaints-intelligence/) · [試す](https://sfc-gh-ooral.github.io/sfguide-complaints-intelligence/try/) · [リポジトリ](https://github.com/sfc-gh-ooral/sfguide-complaints-intelligence) |
| **決済不正調査ワークベンチ**<br>Payment Fraud Investigation Workbench — 不正対策アナリストが、カード決済と即時決済をスコアリングし、関連する口座や端末を可視化し、AIによる案件サマリーで案件を迅速にクローズできるよう支援。 | 決済・カード<br>Payments | リスク管理<br>Risk | [パックを見る](https://sfc-gh-ooral.github.io/sfguide-payment-fraud-workbench/) · [試す](https://sfc-gh-ooral.github.io/sfguide-payment-fraud-workbench/try/) · [リポジトリ](https://github.com/sfc-gh-ooral/sfguide-payment-fraud-workbench) |
| **住宅ローン審査ファイルレビュー**<br>Mortgage Loan File Review — ローン事務担当者と品質管理（QC）レビュー担当者が、借入人の書類からデータを抽出し、申込内容と照合し、融資条件の充足確認を迅速に進められるよう支援。 | 銀行<br>Banking | 業務・オペレーション<br>Operations | [パックを見る](https://sfc-gh-ooral.github.io/sfguide-loan-file-review/) · [試す](https://sfc-gh-ooral.github.io/sfguide-loan-file-review/try/) · [リポジトリ](https://github.com/sfc-gh-ooral/sfguide-loan-file-review) |
| **債権回収優先度コパイロット**<br>Collections Prioritization Copilot — 回収チームが、優先して連絡すべき延滞顧客に、適切な提案と、法令を遵守した配慮ある会話ガイドで対応できるよう支援。 | 銀行<br>Banking | 業務・オペレーション<br>Operations | [パックを見る](https://sfc-gh-ooral.github.io/sfguide-collections-copilot/) · [試す](https://sfc-gh-ooral.github.io/sfguide-collections-copilot/try/) · [リポジトリ](https://github.com/sfc-gh-ooral/sfguide-collections-copilot) |
| **規制変更トラッカー**<br>Regulatory Change Tracker — コンプライアンス部門による新たな規則・ガイダンスの読解を支援。義務事項を社内規程・統制にマッピングし、ギャップを解消まで追跡。 | 金融横断<br>Financial Services | コンプライアンス<br>Compliance | [パックを見る](https://sfc-gh-ooral.github.io/sfguide-regulatory-change-tracker/) · [試す](https://sfc-gh-ooral.github.io/sfguide-regulatory-change-tracker/try/) · [リポジトリ](https://github.com/sfc-gh-ooral/sfguide-regulatory-change-tracker) |
| **機関投資家向けレポーティング**<br>Institutional Client Reporting — 機関投資家の顧客ごとに、パフォーマンス・保有資産・報酬のレポーティングを単一のガバナンスされたデータソースから提供することを支援。AIが四半期レターを下書きし、同じデータをSnowflakeのシェアとして顧客に提供。 | 資産運用<br>Asset Management | 投資<br>Investments | [パックを見る](https://sfc-gh-ooral.github.io/sfguide-institutional-client-reporting/) · [試す](https://sfc-gh-ooral.github.io/sfguide-institutional-client-reporting/try/) · [リポジトリ](https://github.com/sfc-gh-ooral/sfguide-institutional-client-reporting) |
| **リアルタイム決済レイクハウス**<br>Real-Time Payments Lakehouse — 決済イベントを数秒でSnowflakeにストリーミング取り込みすることを支援。他のエンジンからも読めるオープンなIceberg Tablesに保持し、取引量・失敗・異常な急増をリアルタイムに監視。 | 決済・カード<br>Payments | 業務・オペレーション<br>Operations | [パックを見る](https://sfc-gh-ooral.github.io/sfguide-real-time-payments-lakehouse/) · [試す](https://sfc-gh-ooral.github.io/sfguide-real-time-payments-lakehouse/try/) · [リポジトリ](https://github.com/sfc-gh-ooral/sfguide-real-time-payments-lakehouse) |
| **照合・例外処理エージェント**<br>Reconciliation and Exceptions Agent — 元帳・銀行・カストディアンの記録の自動照合を支援。各不一致の原因を裏付け書類から説明し、残った例外を修正案とともに適切なチームへ振り分け。 | 金融横断<br>Financial Services | 業務・オペレーション<br>Operations | [パックを見る](https://sfc-gh-ooral.github.io/sfguide-reconciliation-exceptions-agent/) · [試す](https://sfc-gh-ooral.github.io/sfguide-reconciliation-exceptions-agent/try/) · [リポジトリ](https://github.com/sfc-gh-ooral/sfguide-reconciliation-exceptions-agent) |
| **データプロダクト・パブリッシャー**<br>Data Product Publisher — 独自データセットをガバナンスされたデータプロダクトに変えることを支援。ティア別にパッケージ化し、サンプル質問付きのリスティングを公開。どの利用者が何を使っているかを把握し、価格設定やアップセルに活用。 | 証券・市場<br>Capital Markets | 営業・マーケティング<br>Sales | [パックを見る](https://sfc-gh-ooral.github.io/sfguide-data-product-publisher/) · [試す](https://sfc-gh-ooral.github.io/sfguide-data-product-publisher/try/) · [リポジトリ](https://github.com/sfc-gh-ooral/sfguide-data-product-publisher) |
| **検査対応データガバナンス**<br>Exam-Ready Data Governance — 機微データの所在、閲覧可能な人、報告数値の出所、品質チェックの実施状況を、検査官に数分で示すことを支援。 | 銀行<br>Banking | コンプライアンス<br>Compliance | [パックを見る](https://sfc-gh-ooral.github.io/sfguide-exam-ready-data-governance/) · [試す](https://sfc-gh-ooral.github.io/sfguide-exam-ready-data-governance/try/) · [リポジトリ](https://github.com/sfc-gh-ooral/sfguide-exam-ready-data-governance) |
| **パートナー・データクリーンルーム**<br>Partner Data Clean Room — 加盟店や提携カードのパートナーとの間で、双方が相手の顧客レコードを見ることなく、オーディエンスの重複やキャンペーンのリフトを測定することを支援。 | 銀行<br>Banking | 営業・マーケティング<br>Sales | [パックを見る](https://sfc-gh-ooral.github.io/sfguide-partner-data-clean-room/) · [試す](https://sfc-gh-ooral.github.io/sfguide-partner-data-clean-room/try/) · [リポジトリ](https://github.com/sfc-gh-ooral/sfguide-partner-data-clean-room) |
| **CFOインテリジェンス**<br>CFO Intelligence — 財務部門に、エンティティ横断の損益計算書・貸借対照表・予実比較の単一の信頼できる情報源を提供することを支援。AIによる差異コメントの下書きと、CFOの質問に答えるチャットを提供。 | 銀行<br>Banking | 財務・経理<br>Finance | [パックを見る](https://sfc-gh-ooral.github.io/sfguide-cfo-intelligence/) · [試す](https://sfc-gh-ooral.github.io/sfguide-cfo-intelligence/try/) · [リポジトリ](https://github.com/sfc-gh-ooral/sfguide-cfo-intelligence) |
| **顧客360とネクストベストアクション**<br>Customer 360 and Next Best Action — リレーションシップ部門とマーケティング部門に、預金・カード・ローン・デジタル行動をまたいだ顧客と世帯の統合ビューを提供することを支援。解約スコアや購買傾向スコアと、顧客ごとにランク付けした次の最適オファーを提示。 | 銀行<br>Banking | 営業・マーケティング<br>Sales | [パックを見る](https://sfc-gh-ooral.github.io/sfguide-customer-360-next-best-action/) · [試す](https://sfc-gh-ooral.github.io/sfguide-customer-360-next-best-action/try/) · [リポジトリ](https://github.com/sfc-gh-ooral/sfguide-customer-360-next-best-action) |
| **プライベートマーケット・ディールルーム**<br>Private Markets Deal Room — プライベートマーケット部門に、案件パイプラインとポートフォリオモニタリングのための単一のワークスペースを提供することを支援。案件資料や投資先レポートから条件やKPIを読み取り、コベナンツ違反や計画未達を検知し、すべてのファイルを横断して質問。 | 資産運用<br>Asset Management | 投資<br>Investments | [パックを見る](https://sfc-gh-ooral.github.io/sfguide-private-markets-deal-room/) · [試す](https://sfc-gh-ooral.github.io/sfguide-private-markets-deal-room/try/) · [リポジトリ](https://github.com/sfc-gh-ooral/sfguide-private-markets-deal-room) |

**全 46 パック。**
<!-- CATALOG:END -->

各パックの実行方法は3種類です。

- **ホスト版（「試す」リンクあり）**：ブラウザ上で合成データのまま動きます。アカウントやインストールは不要です。
- **ローカル Quick Start**：リポジトリの README に沿って、手元で合成データを使って動かします。AI の応答はモックで、実際の推論ではありません。
- **Snowflake アカウントで実行**：Regulatory Reporting with Time Travel、Trade Surveillance、AML Transaction Monitoring、Client Data Entitlements、Verified Bank Research などは、合成データを作成する SQL スクリプトを自分のアカウントで実行します。GitHub の **Use this template** にも対応しています。

パックはショーケースであり出発点です。本番利用の認定ではありません。展開する前に、各パックのセットアップ要件・検証結果・コスト・制約を確認してください。

## パックの使い方

1. 業種・業務領域・目的から**探す**。
2. **サンプルを試す。** ホスト版がない場合はローカルの Quick Start に従います。モックの AI 応答は説明用で、実際の推論ではありません。
3. **リポジトリをフォーク**する。パックが対応していれば **Use this template** を選びます。
4. パックの **README に沿って**、自分の Snowflake アカウントに展開する。前提条件、権限、リージョンごとの機能提供状況、コンピュートコストを事前に確認してください。
5. **Cortex Code で自社向けに調整する。** 分離された開発環境で始め、生成された変更は実行前にレビューしてください。

カスタマイズ用のプロンプト例：

> このパックのデータモデルを日本語で説明し、オブジェクトは一切変更せずに、私のサンプルスキーマへのマッピング案を示してください。

> 合成データを、円建て・日本語の項目名を含む私の開発用テーブルに置き換えてください。変更する前に、最小権限のアクセス設計と検証計画を提案してください。

> 日本の規制・業務に合わせた KPI を1つ追加し、その計算方法・テスト・制約を説明してください。

顧客データ、シークレット、自社を特定できる業務ロジックを、公開の issue・PR・サンプルに含めないでください。AI が生成した出力は検証し、利用前に関係する業務部門の責任者を巻き込んでください。

## 追加・更新の方法

[コントリビューションガイド](CONTRIBUTING.md)を読み、[パックテンプレート](TEMPLATE.md)に従ってください。PR では **`packs.json` にエントリを1件追加**し、`python3 scripts/build_readme.py` を実行して README のカタログ表を再生成します。サイト・カード・フィルター・件数・検索は JSON だけで更新されます。HTML や JavaScript の編集は不要です。

日本語版のエントリでは、`title` / `summary` / `images[].alt` を日本語で書き、原文を `titleEn` / `summaryEn` に残し、`jpNote`（日本での活用ポイント）を追加します。`industry` と `function` は原典と同じ英語キーのままにしてください（画面では日本語ラベルで表示されます）。

## カタログをローカルで動かす

リポジトリのルートで：

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

`http://127.0.0.1:8000` を開きます。`index.html` を `file://` で直接開くと、JSON カタログを読み込めないことがあります。

公開サイトは `index.html`・`styles.css`・`app.js`・`packs.json` の4つの静的ファイルと、`assets/` 内のファビコン・リンクプレビュー画像・パックのスクリーンショットだけで構成されます。ビルド工程、フレームワーク、npm 依存、アクセス解析、外部フォント、サードパーティのスクリプトはありません。検索はブラウザ内で完結し、データの取得は同一オリジンの `packs.json` のみです。

### チェック

```bash
python3 -m json.tool packs.json
node --check app.js
# 任意：ブラウザ回帰テスト（Python Playwright と Chromium が必要）
python3 -m unittest discover -s tests -v
```

GitHub Actions が PR と `main` への push のたびにこれらのチェックとブラウザテストを実行します（`.github/workflows/ci.yml`）。毎週月曜には `.github/workflows/pack-check.yml` が `python3 scripts/check_packs.py` を実行し、各パックのリンク切れを検出します。

### GitHub Pages

**Settings > Pages** で **Deploy from a branch**、ブランチ **main**、フォルダ **/ (root)** を選びます。`.nojekyll` は同梱済みです。

### 原典の更新を取り込む

```bash
git remote add upstream https://github.com/sfc-gh-ooral/snow-packs.git
git fetch upstream
git diff HEAD upstream/main -- packs.json   # 追加・変更されたパックを確認
```

新しいパックは `packs.json` に日本語の項目を足して追加し、`scripts/build_readme.py` で README を再生成してください。スクリーンショット（`assets/packs/`）は原典からそのまま取り込めます。

## ライセンスと免責事項

カタログサイトは [Apache 2.0](LICENSE) でライセンスされています。リンク先の各パックには個別のライセンスとアクセス制限があります。

Snow Packs は現状有姿で提供される説明用のサンプルであり、Snowflake の公式製品ではなく、Snowflake サポートの対象外です。顧客データは含まれず、合成データまたは公開データを使用しています。本番利用の前に必ずレビューとテストを行ってください。

本リポジトリの内容は、法務・規制・コンプライアンス・財務上の助言ではありません。AI が生成した出力は不正確な場合があるため、利用前に検証してください。ご自身のアカウントでパックを実行すると、Snowflake のクレジットとストレージの費用が発生します。

Snowflake、Cortex、Snowpark、Streamlit は Snowflake Inc. の商標です。その他の名称は架空のもの、または各所有者に帰属します。

日本語版のカタログ・メタデータ更新日：**2026年12月3日**（原典：2026年12月1日版）。
