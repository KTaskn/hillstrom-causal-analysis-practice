import pandas as pd
from pathlib import Path

# プロジェクトルートのdataディレクトリからファイルを読み込む
PROJECT_ROOT = Path(__file__).parent.parent.parent
PATH_FILE = PROJECT_ROOT / "data" / "Kevin_Hillstrom_MineThatData_E-MailAnalytics_DataMiningChallenge_2008.03.20.csv"

def load() -> pd.DataFrame:
    return pd.read_csv(PATH_FILE)