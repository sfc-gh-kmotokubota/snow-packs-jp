# Snow Pack テンプレート

Snow Pack リポジトリの全体像です。どのファイルがあり、それぞれに何を書き、各トピックをどこに置くかを示します。すべてのパックが満たすべきルールは [CONTRIBUTING.md](CONTRIBUTING.md) にあり、このページでは繰り返しません。

公開済みの 2 つのパックがこのテンプレートに沿っており、実例として参照できます：

- [Workforce Intelligence](https://github.com/sfc-gh-ooral/sfguide-workforce-intelligence)（[ビルドガイド](https://github.com/sfc-gh-ooral/sfguide-workforce-intelligence/blob/main/BUILD-GUIDE.md)）
- [Auto Finance Portfolio Analytics](https://github.com/sfc-gh-ooral/sfguide-auto-finance-portfolio-analytics)（[ビルドガイド](https://github.com/sfc-gh-ooral/sfguide-auto-finance-portfolio-analytics/blob/main/BUILD-GUIDE.md)）

## リポジトリ構成

```text
README.md            Run it: quick start, deploy, objects, cost, limitations, owner
BUILD-GUIDE.md       Understand and adapt it: architecture, KPIs, build with CoCo, map your data
LICENSE              Apache 2.0
app/ components/ lib/  The app, with Sample and Live data sources behind one interface
sql/setup.sql        Snowflake objects and synthetic data, run top to bottom
sql/cleanup.sql      Removes everything setup created
data/README.md       How the synthetic data is generated, and the planted stories
scripts/             Data generator, hosted-example build, screenshot capture
docs/index.html      The GitHub Pages landing page
docs/try/            The hosted example (Sample mode), if you publish one
docs/images/         Screenshots for the landing page
docs/DESIGN.md       Palette, type, layout, and motion choices
```

各ファイルの役割：

| ファイル | 内容 |
|---|---|
| `README.md` | 実行する：クイックスタート、デプロイ、オブジェクト、コスト、制限事項、オーナー |
| `BUILD-GUIDE.md` | 理解して応用する：アーキテクチャ、KPI、CoCo での構築、自社データへのマッピング |
| `LICENSE` | Apache 2.0 |
| `app/` `components/` `lib/` | アプリ本体。Sample と Live のデータソースを 1 つのインターフェースの背後に持つ |
| `sql/setup.sql` | Snowflake のオブジェクトと合成データ。上から下まで実行 |
| `sql/cleanup.sql` | セットアップで作成したものをすべて削除 |
| `data/README.md` | 合成データの生成方法と、仕込んだストーリー |
| `scripts/` | データ生成、ホスト版サンプルのビルド、スクリーンショット撮影 |
| `docs/index.html` | GitHub Pages のランディングページ |
| `docs/try/` | ホストしたサンプル（Sample モード）。公開する場合 |
| `docs/images/` | ランディングページ用のスクリーンショット |
| `docs/DESIGN.md` | 配色、書体、レイアウト、モーションの方針 |

技術スタックは自由です。実例では Next.js を使い、データ層を分割しています（`lib/<topic>-data.ts` のインターフェース、サンプルのソース、Snowflake のソース）。Streamlit のパックでも、`app/` 以外は同じファイル構成を保ちます。

`BUILD-GUIDE.md` は `docs/` ではなくリポジトリのルートに置きます。GitHub Pages は `docs/` を配信し、そこにある Markdown はレンダリングされないためです。

<a id="one-home-for-each-topic"></a>

## 各トピックの置き場所は 1 か所

各トピックは 1 か所にだけ詳しく書きます。それ以外の場所では、多くても 1 文とリンクにとどめます。

| トピック | 置き場所 | それ以外の場所 |
|---|---|---|
| ピッチ、シナリオ、スクリーンショット | `docs/index.html` | README：1 行の概要とリンク |
| 前提条件、クイックスタート、ライブデプロイ手順 | README | BUILD-GUIDE からリンク。コマンドは決してコピーしない |
| 作成されるオブジェクト、コストと所要時間、既知の制限事項 | README | BUILD-GUIDE からリンク |
| Customize with Cortex Code（2〜3 個のプロンプト） | README | BUILD-GUIDE に完全なウォークスルー |
| アーキテクチャ、データフロー、ガバナンスの実現方法、手法の補足 | BUILD-GUIDE | README の「How it works」：3〜5 個の箇条書きとリンク |
| KPI の定義と計算式 | BUILD-GUIDE | アプリとランディングページは値を示し、定義は載せない |
| CoCo での構築、自社データへのマッピング、検証 | BUILD-GUIDE | — |
| データファイル、生成スクリプト、シード、仕込んだストーリー | `data/README.md` | BUILD-GUIDE の KPI 表でストーリー名を示す。README からリンク |
| デザインの方針 | `docs/DESIGN.md` | — |
| ルール（Must と Should）、カタログのスキーマ | [CONTRIBUTING.md](CONTRIBUTING.md) | — |

## README の構成

1. タイトル、1 行の成果、ランディングページとホストしたサンプルへのリンク、スクリーンショット 1 枚、免責事項。
2. **What's inside**：各画面と、それを支える Snowflake の機能を短い表で。
3. **Prerequisites**（前提条件）、**Quick start**（Sample モード）、**Live mode** の手順。
4. **Objects created**（作成されるオブジェクト）と **Expected cost and time**（想定コストと所要時間）。
5. **Known limitations**（既知の制限事項）。
6. **Customize with Cortex Code**：2〜3 個のプロンプトのあとに「完全なウォークスルーは [BUILD-GUIDE.md](BUILD-GUIDE.md) を参照してください。」
7. **How it works**：3〜5 個の箇条書きと BUILD-GUIDE へのリンク。
8. **License and disclaimer**（ライセンスと免責事項）、その後にオーナーとレビューの行：

```text
Owner: Your Name · Last reviewed: Month YYYY · Reviewed by: Reviewer Name
```

`Reviewed by` には、オーナー以外でパックのドメインロジックと表現を確認した人の名前を書きます。誰かが確認するまでは省略してください。

## BUILD-GUIDE の構成

ビルドガイドは、パックをデプロイし、Cortex Code（CoCo）で応用するすべての人のためのものです。パックが何で構成されているか、数値がどう定義されているか、どうすれば自分たちのものにできるかを説明します。構築に関する内容に絞り、平易な言葉で書いてください。

1. **成果と利用者。** ビジネス課題、日常的にアプリを使う人、それぞれが行う意思決定。短い表が分かりやすいです。
2. **アーキテクチャ。** ソースデータから Snowflake のオブジェクトを経てアプリに至る Mermaid 図（GitHub がレンダリングするので、画像を更新し続ける必要がない）と、Snowflake の機能とその使用箇所の表。ガバナンスをどのように実現しているか、またそれが必要な手法（例：ギャップをどう補正するか）を説明します。オブジェクト名は挙げますが、完全な一覧は README に置きます。
3. **KPI。** 1 つの表に、KPI、定義、計算式、ソースオブジェクト、画面、合成データで何が見えるかをまとめます。コードまたは semantic view が使う計算式をそのまま記載し、すべての値をデータと照合してください。仕込んだストーリーの名前を示し、詳細は `data/README.md` に置きます。
4. **Build it with CoCo。** 最初の確認から本番に近い形までを段階に分け、それぞれに CoCo のプロンプトと「完了の条件」を付けます。典型的な段階：パックを理解する、そのままデプロイする、自社データをマッピングする、KPI と画面を調整する、ガバナンスを強化する、検証する。
5. **自社データのマッピング。** ワークシート形式の表：パックのテーブルまたはカラム、その意味、自社のソース、備考。KPI とポリシーが依存するカラムだけを列挙します。
6. **検証。** すでに信頼している数値と KPI をどう突き合わせるか、また誰かが頼りにする前にどのガードレールをテストすべきか。

10 分で読めるガイドを目指してください。1 つのセクションが 1〜2 画面を超えるようなら、別ファイルに分ける前にまず内容を絞り込みます。

### KPI 行の例

[Auto Finance Portfolio Analytics](https://github.com/sfc-gh-ooral/sfguide-auto-finance-portfolio-analytics/blob/main/BUILD-GUIDE.md) より：

| KPI | 定義 | 計算式 | ソース | 画面 | 合成データでの結果 |
|---|---|---|---|---|---|
| 30+ DPD 率 | 月末時点で 30 日以上延滞している有効契約の割合 | `SUM(dpd30_flag) / SUM(open_flag)` | `AUTO_FINANCE_SV` (`payments`) | Overview, Credit risk | 580〜619 のスコア帯：12 か月で 4.0% から 10.1% へ（ストーリー 1） |
| ルック・トゥ・ブック率 | 承認済み申込に対する実行済み契約の割合 | `SUM(funded_flag) / SUM(approved_flag)` | `AUTO_FINANCE_SV` (`applications`) | Overview | 週末は約 41%、平日は 63%（ストーリー 5） |

## プルリクエストを作成する前に

[CONTRIBUTING.md](CONTRIBUTING.md#10-before-you-submit) のチェックリストを実行し、上記のどのトピックも 2 つのファイルで詳しく書かれていないことを確認してください。
