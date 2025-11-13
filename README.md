# Instacart Market Basket Analysis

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
