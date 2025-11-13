# Hillstrom: The MineThatData E-Mail Analytics And Data Mining Challenge

データサイエンスと因果推論の学習プロジェクト。『効果検証入門』を参考に、E-Mail Analyticsデータセットを使用した各種分析手法を実践します。

## プロジェクト構成

```
analysis/
├── data/               # データセット
├── scripts/            # 分析スクリプト
│   ├── utils/         # 共通ユーティリティ
│   └── 00_summary/    # データ要約分析
├── outputs/           # 中間出力
├── results/           # 最終結果
└── docker-compose.yml # Docker設定
```

## セットアップ

### 必要環境
- Docker
- Docker Compose

### 環境構築

1. リポジトリをクローン
```bash
git clone <repository-url>
cd analysis
```

2. Dockerコンテナのビルドと起動
```bash
docker-compose up -d --build
```

## スクリプトの実行方法

### 基本的な実行方法

プロジェクトルートから直接実行：
```bash
docker-compose exec analysis python scripts/00_summary/summarize.py
```

### コンテナ内で実行

コンテナに入って実行することも可能：
```bash
# コンテナに入る
docker-compose exec analysis bash

# スクリプトを実行
python scripts/00_summary/summarize.py

# または絶対パスで実行
python /app/scripts/00_summary/summarize.py
```

### 新しいスクリプトの追加

新しい分析スクリプトを追加する場合、以下の構造に従ってください：

```python
# scripts/01_new_analysis/your_script.py
from scripts.utils.loader import load

if __name__ == "__main__":
    df = load()
    # your analysis code
```

実行方法：
```bash
docker-compose exec analysis python scripts/01_new_analysis/your_script.py
```

## JupyterLabでのインタラクティブ分析

### 起動とアクセス

Docker環境を起動すると、JupyterLabが自動的に起動します：

```bash
docker-compose up -d --build
```

ブラウザで以下のURLにアクセス：
```
http://localhost:8888
```

認証トークンは不要で、そのままアクセスできます（ローカル開発専用設定）。

### Notebookファイルの配置

Notebookファイルは各分析ディレクトリ内に作成してください：

```
scripts/
├── utils/
│   ├── __init__.py
│   └── loader.py
├── 00_summary/
│   ├── __init__.py
│   ├── summarize.py          # Pythonスクリプト
│   └── analysis.ipynb        # Jupyter Notebook
└── 01_rct/
    └── experiment.ipynb      # Jupyter Notebook
```

### Notebook内でのインポート

Notebookでも同じimport構文が使えます：

```python
from scripts.utils.loader import load

# データを読み込む
df = load()

# データの確認
df.head()
```

### スクリプト実行（従来通り）

JupyterLabのターミナル機能を使ってスクリプトを実行することもできます：

1. JupyterLabのメニューから「File」→「New」→「Terminal」を選択
2. ターミナルで以下のコマンドを実行：

```bash
python scripts/00_summary/summarize.py
```

または、ホストマシンから実行：

```bash
docker-compose exec analysis python scripts/00_summary/summarize.py
```

### 注意事項

- **セキュリティ**: トークン認証を無効化しているため、外部ネットワークに公開しないでください
- **Notebookの管理**: 大きなNotebookファイルは、Gitコミット前に「Edit」→「Clear All Outputs」で出力をクリアすることを推奨
- **.ipynb_checkpoints**: 自動保存ファイルはGitで管理されません（.gitignoreで除外済み）

## 技術仕様

- Python 3.11
- 主要ライブラリ：pandas, numpy, matplotlib, seaborn, scikit-learn, statsmodels
- 実行環境：Docker (Python 3.11-slim)
- PYTHONPATH: `/app` (自動設定済み)

## 予定している分析

詳細は `ROADMAP.md` を参照してください。

- データ要約分析
- ランダム化比較試験 (RCT)
- 回帰分析
- 傾向スコアマッチング
- 差分の差分法 (DID)
- 回帰不連続デザイン (RDD)
- RFM分析
- その他の因果推論手法

## 参考文献

- 『効果検証入門』
- Hillstrom E-Mail Analytics Dataset

## ライセンス

このプロジェクトは学習目的で作成されています。
