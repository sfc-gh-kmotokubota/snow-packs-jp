# Snow Pack を投稿する

> **日本語版について:** このリポジトリは [sfc-gh-ooral/snow-packs](https://github.com/sfc-gh-ooral/snow-packs) の日本向けローカライズ版です。パック本体の提出ルールは原典に準拠します。日本語版では packs.json の各パックに日本語の title / summary / imageAlts と、日本の規制・商習慣への読み替えを書く `jpNote` を追加してください（原文は titleEn / summaryEn に保持）。

このガイドは、作りながら参照してください。そうすれば、手戻りなしでリポジトリを [Snow Packs](https://sfc-gh-ooral.github.io/snow-packs/) に掲載できる状態にできます。カタログはお客様向けで、読み手はお客様や見込み客のビジネス担当者・技術担当者です。

パックは 3 つの要素で構成されます。**GitHub Pages のガイド**（ランディングページ）、お客様がクリックして操作できる **アプリ**、そしてコード一式を置いた **公開リポジトリ** です。Snow Packs はガイドとリポジトリへのリンクを掲載し、カードにはアプリのスクリーンショットを表示します。

**新しいパックには必ずアプリを含めてください。** ビジネスリーダーの多くは Snowflake にログインしたことがない、あるいはコードを実行する権限を持っていません。そのため、アプリは合成データで動く **アカウント不要モード** でも動作する必要があります。数分間クリックするだけで、何ができるのかが分かるようにしてください。スクリプトやワークシートだけのパックは、新規掲載として受け付けなくなりました。既存のものはフロントエンドを追加してアップグレード中です。

**Must** は掲載前に必須の項目です。**Should** は強く推奨する項目で、対応しなかったものはプルリクエストで明記してください。

## 1. ユースケースを選ぶ

- **Must:** 機能（「Time Travel のデモ」）からではなく、特定の業界で通じるビジネス課題（例：「提出済みの規制報告を当時のとおりに再現する」）から出発してください。
- **Must:** 主となる **業界（industry）** と **業務機能（function）** をそれぞれ 1 つ選んでください。可能な限り既存のカタログラベルを再利用します：Banking, Insurance, Payments, Capital Markets, Wealth Management, Asset Management, Financial Services · Finance, Operations, Risk, Compliance, Claims, Underwriting, Advisory, Investments。新しいラベルは自動的にフィルターチップになります。
- **Should:** まずカタログを確認してください。アイデアが **Work in progress**（準備中）のコンセプトと一致する場合は、プルリクエストでその旨を記載してください。あなたのパックがそのプレースホルダーを置き換えます。

## 2. リポジトリの準備

- **Must:** 自分の GitHub アカウント配下に公開リポジトリを作成し、`sfguide-<short-topic>` の形式で、小文字とハイフンで命名してください。
- **Must:** `LICENSE` ファイルを置いてください。カタログに合わせて **Apache 2.0** を使用します。ライセンスがないと、誰もコードを合法的に再利用・改変できません。
- **Must:** GitHub Pages を有効にしてください（**Settings > Pages > Deploy from a branch**、`main`、`/ (root)` または `/docs`）。`_` で始まるフォルダを使う場合は `.nojekyll` を追加します。
- **Should:** **Settings > Template repository** をオンにして、読み手に **Use this template** ボタンが表示されるようにしてください。fork / clone の手順を文書化する方法でも構いません。
- **Should:** 短いリポジトリ説明とトピック（例：`snowflake`、`financial-services`、`compliance`）を追加してください。

- **Should:** [TEMPLATE.md](TEMPLATE.md) のレイアウトと構成に従ってください。各トピックをどのファイルに書くかが示されているので、README、ビルドガイド、データの説明が重複しなくなります。

## 3. ランディングページ

初めて見るお客様に向けて書いてください。ランディングページはあなたのプレゼンです。できるだけ洗練させ、ビジュアルを豊富にして、読み手が「自分たちでも何が実現できるか」を具体的にイメージできるようにします。

- **Must:** 最初の画面で、ビジネス課題と成果を平易な言葉で示してください。1 行の見出しと、1 段落のシナリオです。
- **Must:** 完成品を **動作中のアプリのスクリーンショット** で見せてください（[CoCo でスクリーンショットを撮る](#capture-screenshots-with-coco) を参照）。何も実行しなくても結果が理解できるようにします。
- **Must:** すべてのスクリーンショットに、何を見ているのか、どの Snowflake の機能で実現しているのかを説明するキャプションと、代替テキスト（alt）を付けてください。
- **Should:** 複数のスクリーンショット（まず全体像、次に主要なドリルダウン）や、メインのワークフローを示すキャプション付きの短い動画や GIF でストーリーを伝えてください。
- **Must:** 各ステップやコンポーネントを支える Snowflake の機能名を明記してください（例：「MATCH_RECOGNIZE が見せ玉（spoofing）のシーケンスを検出」）。実際に使い、テストした機能だけを記載します。
- **Must:** 合成データであること、ロジックは例示であること、本番利用や規制・コンプライアンス上の助言ではないことを示す免責事項を目に見える形で表示してください。
- **Must:** リポジトリと関連する Snowflake ドキュメントへのリンクを掲載してください。
- **Should:** 前提条件、所要時間、想定コストをページ上部付近に示してください。
- **Should:** スマートフォン幅の画面とダークモードでも表示が崩れないようにしてください。
- **Should:** トラッカーやアナリティクスは使わないでください。小さなライブラリ（例：シンタックスハイライター）は CDN から読み込まず、リポジトリに同梱します。
- **Must not:** Snowflake の公式ロゴファイルや商標登録された画像を使わないでください。汎用アイコンやテキストのワードマークは問題ありません。
- **Must not:** 社内の営業活動（「SE はこれを使って…」「お客様からよく聞かれるのは…」）を記述しないでください。読み手のビジネスの話に徹します。

<a id="capture-screenshots-with-coco"></a>

### CoCo でスクリーンショットを撮る

スクリーンショットはアプリに合った方法で撮って構いません。最も簡単なのは、完成したアプリを CoCo に起動させ、内蔵ブラウザで撮影してもらう方法です。

1. まず **CoCo のブラウザウィンドウを最大化** してください。スクリーンショットがフルサイズになり、レイアウトが狭いパネルに押し込まれません。
2. CoCo に、合成データ（アカウント不要モードがあればそのモード）でアプリを起動し、内蔵ブラウザで開くよう依頼します。
3. メインのワークフローをクリックして進め、主要な画面ごとにスクリーンショットを撮るよう依頼します。例：「Run the app, click through the overview, a drill-down, and the AI Q&A, and take a full-window screenshot of each. Save them to `docs/images/`.」
4. すべての画像を確認します。合成データのみであること、アカウント URL、ユーザー名、トークン、社内用のタブが写っていないこと。
5. CoCo に、キャプションと代替テキスト付きで画像をランディングページに追加するよう依頼し、デスクトップ幅とスマートフォン幅でページを確認します。

キャプチャスクリプト（例：Playwright）や自分のスクリーンショットツールでも構いません。どの方法でも 16:10 での撮影を目安にし、普段使っているサインイン済みのブラウザからは撮らないでください。アカウント URL、ユーザー名、社内タブが写り込む可能性があります。

画像はリポジトリ内（例：`docs/images/`）に置き、1 枚あたり 500 KB 未満が理想です。UI が変わったら必ず更新してください。

**動画（任意）。** メインのワークフローを示す 15〜30 秒のキャプション付きクリップや GIF は、ランディングページで非常に効果的です。任意の画面録画ツールや Playwright などで録画し、ローカルでエンコード（例：ffmpeg）してください。画面上の数値はすべてパックの合成データに由来するものでなければなりません。根拠のない主張、ストック映像、モックの UI は追加しないでください。

## 4. アプリ

お客様の記憶に残るのはアプリです。SQL のツアーではなく、日常的にそれを使う人のための体験を作ってください。たとえば調査担当者の受信箱、ポートフォリオダッシュボード、エージェントとのチャットなどです。

- **Must:** 実際のワークフロー（ナビゲーション、ドリルダウン、主要な意思決定やアクション）を備えたエンドユーザー向けアプリ。以下のいずれでも構いません：
  - Snowflake にも接続できる **ローカル Web アプリ**（例：React などのフレームワーク）。
  - **Streamlit in Snowflake**、または **Snowpark Container Services** 上のアプリ。
  - アプリ内に組み込んだ **Cortex Agent** または **Cortex Analyst** のチャット体験。
- **Must:** **アカウント不要モード**：アプリが同梱の合成データで動作し、**Snowflake アカウント、認証情報、README のクイックスタート以外のインストールが一切不要** であること。カタログエントリでは `setup` を `local` に設定します。GitHub Pages 上でホストした静的版があればさらに良く、その URL を `demoUrl` に入れるとカードに **Try it!** が表示されます。動作するサンプルがある場合、カードのスクリーンショット **Preview** は置き換えられますが、スクリーンショットはパックの詳細とサイトのヘッダーには引き続き表示されます。
- **Must:** アカウント不要モードでは、シミュレーションしているものを明確にラベル付けしてください。たとえば、ライブ推論ではなくモックの Cortex 出力には「Sample AI response」と表示します。
- **Must:** 同じアプリを合成データ上で Snowflake に接続して動かす **ライブモード**。読み手が実際の機能を確認し、自社データに合わせて応用できるようにします。
- **Should:** アプリのヘッダーに、現在のモードを常に表示する **Sample / Live スイッチ** を設けてください。Snowflake 接続が設定されている場合は Live をデフォルトにしつつ、接続があっても Sample モードのままでいられるようにします。接続がない状態で Live を選んだ場合は、セットアップ手順（例：`.env.local` に書く行と再起動コマンド）または README へのリンクを表示します。ブラウザで Snowflake の認証情報を収集してはいけません。GitHub Pages でホストしたサンプルは常に Sample モードなので、そのスイッチはリポジトリのライブモード手順を案内するようにします。黙ってフォールバックしないでください。ライブ呼び出しが失敗したら、サンプルデータではなくエラーを表示します。
- **Must:** シミュレーションした AI 呼び出しを本物らしく見せてください。Sample モードでは、スクリプト化した回答を表示する前に数秒待ち（例：4〜8 秒、少しランダムな揺らぎを入れる）、ライブ経路が実際に行う処理を名前で示す段階的な進捗ステップを表示します。例：「Applying row access policy」「Generating SQL with Cortex Analyst」「Checking the response with Cortex Guard」。スクリプト化した回答には引き続きサンプルであることを明示します。Live モードでは、実際の呼び出し中に同じステップを表示し（遅延は追加しない）、計測したレイテンシを表示します。ステップは事実に即したものにし、ライブ経路が実際に行う処理だけを列挙してください。
- **Should:** Snowflake の機能を UI 上で見えるようにしてください。たとえば、その機能を使うコンポーネントに「Powered by Cortex Agents」や「Row access policy applied」といった小さなバッジを付けます。
- **Should:** 仕上がりの品質は重要です。一貫したスタイル、現実味のある合成の名前や数値、メインフロー上に空の状態やエラー画面がないこと。
- **Must:** ホストしたサンプルはスマートフォン幅（約 390 px）で使えること。ページの横スクロールがなく、ナビゲーションに到達でき、幅の広い表やチャートは自身のボックス内でスクロールすること。

<a id="design-and-polish"></a>

### デザインと仕上げ

Snow Packs は、スターターテンプレートではなく、初めて訪れた人が使ってみたくなるプロダクトのように見えるべきです。[Auto Finance Portfolio Analytics](https://sfc-gh-ooral.github.io/sfguide-auto-finance-portfolio-analytics/try/) と [Workforce Intelligence](https://sfc-gh-ooral.github.io/sfguide-workforce-intelligence/try/) を品質の基準としつつ、あなたのパック独自の見た目にしてください。そこに至る方法は自由です。

- **Must:** プロフェッショナルでエンタープライズ品質のアプリシェル：分かりやすいナビゲーション、ロゴマークまたはワードマーク、目に見える Sample / Live インジケーター。
- **Must:** 生のテーブルではなく、目的に合わせて作り込んだ画面：トレンド付きの KPI、読みやすいチャート、並べ替えやフィルターができる一覧、ドリルダウンの詳細ビュー。
- **Must:** 独自の見た目。他のパックの配色、レイアウト、ヒーローを再利用しないでください。ランディングページとアプリは 1 つのビジュアルアイデンティティを共有します。
- **Must:** アプリのタイトルにはパックの平易な名前（例：「Workforce Intelligence」）を使ってください。内容に合う実在の平易な単語（例：「Odometer」）は構いませんが、造語のブランド名は作らないでください。
- **Should:** 配慮されたモーションと状態表示：トランジション、ローディングスケルトン、役に立つ空・ローディング・エラー状態。両方のカラースキームで読みやすいコントラスト（WCAG AA）。
- **Should:** デザイン上の選択（配色、書体、レイアウト）を `docs/DESIGN.md` に簡潔に記録し、後続のコントリビューターが一貫性を保てるようにしてください。

### CoCo でフロントエンドを追加する

動作する SQL スクリプトやノートブックがすでにありますか？ その上にアプリを作るよう CoCo に依頼しましょう。例：

- 「Build a Streamlit app on top of the views in `sql/<topic>.sql`: an alert queue sorted by severity, with a drill-down that shows each case's timeline. Add a mock-data mode that reads `data/sample_results.json` so it runs without a Snowflake connection.」
- 「Turn this guide into a local React app with a sidebar, a KPI dashboard, and a detail page. Use the captured results as mock data, and label every mocked AI response.」
- 「Add a 'View as' role switcher that shows how the same data looks to each persona, using the row access and masking policies in the script.」
- 「Add a Sample / Live switch to the header. When there's no Snowflake connection, show the setup steps instead of switching. In Sample mode, make each AI button wait a few seconds and show staged reasoning steps that match what the live call does.」

その後、CoCo にアプリを起動してワークフローをクリックして進め、ランディングページとカタログカード用のスクリーンショットを撮るよう依頼します（[CoCo でスクリーンショットを撮る](#capture-screenshots-with-coco) を参照）。

## 5. Snowflake のセットアップとサンプルデータ

- **Must:** リポジトリで生成する、または同梱する **合成データ** だけで完結させてください。スクリーンショットと読み手の結果が一致するよう **決定論的に**（固定シードで、毎回同じ数値になるように）生成し、仕込んだストーリーを `data/README.md` に記載します。
- **Must:** Snowflake のセットアップは自己完結させてください。専用のデータベースとウェアハウス（XSMALL、短い自動サスペンド）を作成し、既存のものには一切変更を加えません。
- **Must:** セットアップで作成したもの（データベース、ウェアハウス、ロール、タスク、アプリ、Dynamic Table）をすべて削除するクリーンアップ手順を含めてください。
- **Should:** セットアップは 1 つのワークシートまたはノートブックで、上から下まで検索・置換なしで実行できるようにしてください。

## 6. セキュリティと最小権限

- **Must:** 認証情報、トークン、キー、アカウント識別子、秘密情報を含む URL、社内ホスト名を、コード、スクリーンショット、サンプル出力、**コミット履歴** に含めないでください。漏えいした場合は直ちに失効させ、その後履歴を書き換えます。ホスティングプラットフォームの非公開のセキュリティ報告手順で報告し、Issue には決して再掲しないでください。
- **Must:** キャプチャした出力のユーザー名は伏せ字にしてください（例：`<YOUR_USER>`）。
- **Should:** `USE ROLE ACCOUNTADMIN` だけでなく、**最小権限のパス** を用意してください。サンプルに必要な権限だけを持つデモ用ロールを作成する短いブロックです。規制下にあるお客様からは必ず聞かれます。
- **Should:** エディション要件（例：マスキング、Access History、1 日を超える Time Travel には Enterprise が必要）を記載し、可能であれば Standard Edition での代替手段も示してください。

## 7. 顧客データと機密保持

- **Must not:** 名前を変えたとしても、顧客名、ロゴ、データ、識別子、アカウント情報、特定可能なビジネスロジックを含めないでください。匿名化した顧客レコードではなく、合成データから始めます。
- **Must not:** 商談、社内プログラム、社内限定プロジェクト、未公開のロードマップ機能に言及しないでください。
- **Must:** 一般提供（GA）の機能、または明確にラベル付けしたプレビュー機能を使用してください。

## 8. README とビルドガイド：デプロイと応用

README はパックの実行方法を、`BUILD-GUIDE.md` は仕組みと応用方法を説明します。それぞれの構成は [TEMPLATE.md](TEMPLATE.md) にあります。

README には以下を記載します：

- **Must:** 前提条件：エディション、ロール、機能、テスト済みバージョン、必要に応じてリージョン。
- **Must:** ステップごとの実行手順と、作成されるオブジェクトの一覧（オブジェクトの表が分かりやすいです）。
- **Must:** 想定されるコンピュートコストと所要時間。
- **Must:** 既知の制限事項を正直に記載（例：「Dynamic Tables don't support MATCH_RECOGNIZE, so spoofing runs on demand」）。
- **Must:** パックに合わせた 2〜3 個のプロンプトを含む **Customize with Cortex Code** セクション。例：
  - 「Explain this pack's data model and map it to my schema without changing any objects.」
  - 「Replace the synthetic data with my development tables. Propose least-privilege access and a validation plan first.」
  - 「Adjust the alert thresholds for my volumes and explain the trade-offs.」
- **Must:** **オーナー** と **最終レビュー日**。例：`Owner: Jane Doe · Last reviewed: November 2026`。オーナー以外の誰かがドメインロジックを確認したら `· Reviewed by: <name>` を追加します。
- **Must:** ライセンスと現状有姿（as-is）の免責事項：例示用のサンプルであり、Snowflake の公式製品ではなく、Snowflake Support のサポート対象外であること。

リポジトリのルートにある `BUILD-GUIDE.md` には以下を記載します：

- 新規パックは **Must**、2026 年 12 月より前に掲載されたパックは **Should**：アーキテクチャ（図と使用している Snowflake の機能）、コードが使う計算式を載せた KPI 表、段階的な **Build it with CoCo** のウォークスルー、データマッピングのワークシート、検証手順を含むビルドガイド。
- **Must:** KPI の計算式と値が、コードおよび合成データと一致していること。
- **Should:** コマンド、オブジェクト、制限事項はコピーせず、README へのリンクにしてください。

## 9. 主張と言葉づかい

- **Must:** 成果は保証ではなく可能性として表現してください（「アナリストが…を見つけやすくなる」）。「レビュー時間を 80% 削減」のような計測していない数値は避けます。
- **Must:** 仕込んだケースや合成データによる結果には限定を付けてください。例：「**この合成データセットでは** アラート 12 件、誤検知なし」。
- **Should:** お客様向けのページでは「デモ」ではなく「サンプル（example）」「ガイド」「ショーケース」という言葉を使ってください。
- **Should:** 短く平易な文で書き、業界の略語は最初に一度定義してください。

<a id="10-before-you-submit"></a>

## 10. 提出前のチェック

- [ ] サインアウトしたブラウザウィンドウで Pages の URL とリポジトリを開き、どちらも正しく表示されることを確認した。
- [ ] セットアップを実行し、ライブモードですべての画面と AI 機能をクリックして確認し、README 用にコストと所要時間を記録した。その後クリーンアップを実行し、何も残っていないことを確認した。
- [ ] ページの出力が、現時点でサンプルが生成する内容と一致している。
- [ ] ファイルと履歴から秘密情報や実名を検索した（例：`git log -p | grep -iE "password|token|secret|account"`）。
- [ ] `LICENSE`、オーナー、レビュー日がある。
- [ ] **Customize with Cortex Code** セクションがある。
- [ ] `BUILD-GUIDE.md` があり、同じトピックを README と両方で詳しく書いていない（[TEMPLATE.md](TEMPLATE.md#one-home-for-each-topic) を参照）。
- [ ] 新しく clone した状態から、README のクイックスタートだけでアプリがアカウント不要モードで動作する。
- [ ] ランディングページに、動作中のアプリのキャプション付きスクリーンショットがある。
- [ ] すべてのスクリーンショットに実データ、アカウント URL、ユーザー名、秘密情報が写っていないか確認した。
- [ ] スマートフォン幅でページを確認した。
- [ ] サインアウトした状態でホストしたサンプルを確認した：すべてのスクリプトとスタイルシートが読み込まれ（404 なし）、アプリが描画される。
- [ ] [デザインと仕上げ](#design-and-polish) のすべての項目を満たしている。

## 11. カタログにパックを追加する

1. このリポジトリを fork し、ブランチを作成します。
2. 以下のスキーマに従って、[`packs.json`](packs.json) にオブジェクトを 1 つ追加します。日本語版では、日本語の `title` / `summary` / `images[].alt` と `jpNote` を書き、原文の英語は `titleEn` / `summaryEn` に保持します。
3. アプリの主要画面の **カードプレビュー用スクリーンショットを 2〜8 枚**（メインダッシュボードを最初に）追加し、`assets/packs/<id>-1.jpg`、`<id>-2.jpg` のように保存します。16:10、960×600、1 枚あたり 100 KB 未満が理想です。読み手がカードの **Preview** にホバーまたはタップするとカルーセルで表示され（`demoUrl` があるカードは代わりに **Try it!** を表示）、パックの詳細にも表示されます。画像はあなたのリポジトリではなくこのリポジトリに置くため、カタログが外部の画像を読み込むことはありません。
4. [`README.md`](README.md) の **Catalog** 表に、対応する行を 1 行追加します。
5. `python3 -m http.server 8000 --bind 127.0.0.1` でこのサイトをローカルで配信し、検索、フィルター、結果 0 件の表示、キーボード操作、狭い画面のレイアウト、両方のカラースキームを確認します。
6. プルリクエストを作成してチェックリストを埋め、対応しなかった **Should** 項目や制限事項を記載します。

**JSON エントリを 1 つ追加するだけで、Web サイト全体が更新されます：** カード、フィルター、件数、検索。GitHub の Markdown は `packs.json` を表示できないため、README の表は人が読むための別のミラーです。サイトのコード変更やビルド手順は不要です。

まだ作り始める段階ではありませんか？ [提案フォーム](https://github.com/sfc-gh-ooral/snow-packs/issues/new?template=pack-proposal.md) を使ってください。

### カタログのスキーマ

```json
{
  "id": "contact-driver-analytics",
  "title": "コンタクト要因分析",
  "titleEn": "Contact Driver Analytics",
  "summary": "問い合わせ要因、感情の推移、通話記録のインサイトを 1 つの画面でつなぎ、再問い合わせやエスカレーションを減らす機会を見つけます。",
  "summaryEn": "Find opportunities to reduce repeat contacts and escalations by connecting call drivers, sentiment trends, and transcript insights in one view.",
  "jpNote": "日本のコールセンターにおける苦情対応・顧客本位の業務運営（金融庁「顧客本位の業務運営に関する原則」）の観点で、苦情・要望の分類と傾向把握に読み替えて活用できます。",
  "industry": "Financial Services",
  "function": "Operations",
  "outcome": "serve-clients",
  "features": ["Cortex AI", "Sentiment Analysis", "Text Classification"],
  "tags": ["contact center", "calls", "customer experience"],
  "setup": "local",
  "images": [
    { "src": "assets/packs/contact-driver-analytics-1.jpg", "alt": "ダッシュボード：通話件数、感情、エスカレーションの KPI と週次トレンド" },
    { "src": "assets/packs/contact-driver-analytics-2.jpg", "alt": "AI インサイト：Cortex によるエグゼクティブサマリー、主な発見、推奨事項" }
  ],
  "pagesUrl": "https://YOUR-OWNER.github.io/YOUR-PACK/",
  "demoUrl": "",
  "repoUrl": "https://github.com/YOUR-OWNER/YOUR-PACK",
  "author": "Your name",
  "updated": "2026-11"
}
```

- `id`：一意で、kebab-case。
- `title`：日本語のパック名（日本語版）。
- `titleEn`：原典の英語タイトル（日本語版で追加。原文を保持）。
- `summary`：1 文で、ビジネス成果を先に書き、計測していない約束は含めない（日本語版では日本語で記載）。
- `summaryEn`：原典の英語サマリー（日本語版で追加。原文を保持）。
- `jpNote`：日本での活用ポイント。日本の規制・商習慣への読み替え（例：金融庁の監督指針、FISC 安全対策基準、日本固有の商慣行など）を書きます。**日本語カタログでは必須** です。
- `features`：検証済みの機能を列挙した、空でないリスト。
- `pagesUrl`、`repoUrl`：検証済みの恒久的な HTTPS URL。認証用のノンスや有効期限付きの署名付き URL は決して使わないでください。
- `demoUrl`：インストール不要でホストされたサンプルがあればその URL。なければ空文字列にし、カードは読み手をリポジトリに案内します。ローカルサーバーのアドレスやセットアップ手順はここに入れないでください。
- `author`、`updated`：オーナーと最新レビューの `YYYY-MM`（README と一致させる）。公開されたカードにはオーナーが **By Your Name** と表示され、すべてのオーナーはカタログ下部の **Built by** 欄に表示されます。

任意のフィールド：

- `authorUrl`：カード上のあなたの名前に付ける任意のリンク。例：`https://www.linkedin.com/in/your-handle`。LinkedIn のプロフィール URL のみ受け付けます。自分自身のプロフィールだけを追加してください。work-in-progress のエントリでは使用できません。
- `featured`：カタログのメンテナーが設定するもので、コントリビューターの PR では設定しません。featured のパックはデフォルト表示の先頭に並び、それ以外は業界ごとに交互に並びます（ホストされたサンプルがあるものと新しいパックが先）。
- `outcome`：パックが表示されるビジネス成果のタイル：`catch-financial-crime`、`prove-compliance`、`manage-risk`、`serve-clients` のいずれか。新規パックでは必須です。合うものがなければメンテナーに相談してください。新しい成果は `app.js` に追加されます。
- `images`：2〜8 枚のプレビュー用スクリーンショット。それぞれ `{ "src": "assets/packs/<id>-<n>.jpg", "alt": "…" }`（`.jpg`、`.png`、`.webp`）。`alt` テキストはカルーセルのキャプションも兼ねるため、画面に何が表示されていて、どの機能で実現しているかを説明してください（日本語版では日本語で記載）。新規パックでは必須で、最低 1 枚がチェックされます。work-in-progress のエントリでは使用できません。
- `setup`：アプリがアカウント不要モードで動作する場合は `local`（デフォルト）。`snowflake` は、読み手のアカウント内でのみ動作する古い掲載のためだけのものです。セクション 4 を参照。work-in-progress のエントリでは使用できません。
- `tags`：追加の検索用プレーンテキスト。機能タグはすでに検索対象です。
- `workInProgress`：真偽値、デフォルトは `false`。承認されたプレースホルダーのコンセプトに限り `true` を使います。`features` を `[]` に、3 つの URL をすべて空文字列にし、ユースケースは計画として記述します（実装に関する主張やリリース日は書かない）。カードには **Work in progress** と表示され、リンクや機能タグは表示されません。パックを公開する際はこのフラグを削除し、検証済みの機能とリンクを追加します。
- `access`：`public`（デフォルト）または `internal`。internal の掲載にはメンテナーの承認が必要で、公開しても問題のない説明だけを記載します。これはラベルであり **アクセス制御ではありません**。JSON はすべて公開されるため、リンク先で認証を強制する必要があります。

## 最新の状態に保つ

- Snowflake の機能や構文が変わったらアプリとセットアップを再実行し、UI が変わっていればスクリーンショットとカードのプレビューを更新したうえで、README とカタログのレビュー日を更新してください。
- リンク切れは速やかに修正し、リポジトリを移動またはアーカイブする場合はメンテナーに知らせてください。
- 根拠が古くなったら検証メモを更新してください。
- 担当から離れる場合は、他の人にオーナーを引き継ぐか、パックの掲載取り下げを依頼してください。

メンテナーは、このガイドに照らして追加内容をレビューします。掲載は推奨、認定、本番利用の承認、Snowflake Support による対応の約束を意味するものではなく、メタデータのレビューはエンドツーエンドのデプロイ検証ではありません。

## 免責事項

Snow Packs は現状有姿（as-is）で提供される例示用のサンプルであり、Snowflake の公式製品ではなく、Snowflake Support のサポート対象外です。顧客データは含まれていません。本番環境で利用する前に、必ずレビューとテストを行ってください。
