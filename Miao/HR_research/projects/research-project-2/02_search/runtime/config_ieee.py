from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Config:
    TOPIC_TERMS: list = field(default_factory=lambda: ['bearing fault diagnosis',
 'rotating machinery',
 'mechanical fault detection',
 'vibration signal analysis',
 'rolling element bearings',
 'aero-engine components'])
    CONTROL_TERMS: list = field(default_factory=lambda: ['few-shot learning',
 'variable operating conditions',
 'domain adaptation',
 'cross-domain transfer',
 'small sample diagnosis'])
    METHOD_TERMS: list = field(default_factory=lambda: ['meta-transfer learning',
 'channel attention mechanism',
 'maximum mean discrepancy',
 'time-frequency analysis',
 'deep neural networks'])

    START_YEAR: int = 2018
    END_YEAR: int = 2024
    MAX_ITEMS: int = 40
    ROWS_PER_PAGE: int = 25
    SLEEP_S: float = 0.8

    SORT_BY: str = "citationCount"
    SORT_DESC: bool = True
    TOP_N_AFTER_SORT: int = 100
    HEADLESS: bool = False

    TEMP_PROFILE_PARENT: Path = Path("./tmp_profiles").resolve()
    BASE_DIR: Path = Path(r"C:\Code\Smart-Manufacturing-Competition\Miao\HR_research\projects\research-project-2\03_papers").resolve()
    PDF_DIR: Path = Path(r"C:\Code\Smart-Manufacturing-Competition\Miao\HR_research\projects\research-project-2\03_papers\pdfs").resolve()
    META_CSV: Path = Path(r"C:\Code\Smart-Manufacturing-Competition\Miao\HR_research\projects\research-project-2\03_papers\metadata\ieee_metadata.csv").resolve()
    PARAMS_JSON: Path = Path(r"C:\Code\Smart-Manufacturing-Competition\Miao\HR_research\projects\research-project-2\03_papers\metadata\ieee_query_params.json").resolve()

    DOWNLOAD_PDFS: bool = True
    IEEE_HOME_URL: str = "https://ieeexplore.ieee.org/"
    IEEE_SEARCH_REFERER: str = "https://ieeexplore.ieee.org/search/searchresult.jsp"


cfg = Config()
