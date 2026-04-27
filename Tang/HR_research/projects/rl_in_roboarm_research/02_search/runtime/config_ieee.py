from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Config:
    TOPIC_TERMS: list = field(default_factory=lambda: ['robotic arm control',
 'low-dimensional manipulators',
 'PID control',
 'reinforcement learning',
 'trajectory tracking',
 'adaptive control'])
    CONTROL_TERMS: list = field(default_factory=lambda: ['disturbance rejection',
 'trajectory tracking',
 '2-DOF planar manipulator',
 'single-task learning',
 'joint-space control'])
    METHOD_TERMS: list = field(default_factory=lambda: ['TD3 algorithm',
 'gain scheduling',
 'hybrid PID-DRL',
 'bounded parameter adaptation',
 'error history encoding'])

    START_YEAR: int = 2020
    END_YEAR: int = 2024
    MAX_ITEMS: int = 40
    ROWS_PER_PAGE: int = 25
    SLEEP_S: float = 0.8

    SORT_BY: str = "citationCount"
    SORT_DESC: bool = True
    TOP_N_AFTER_SORT: int = 100
    HEADLESS: bool = False

    TEMP_PROFILE_PARENT: Path = Path("./tmp_profiles").resolve()
    BASE_DIR: Path = Path(r"C:\Code\Smart-Manufacturing-Competition\Tang\HR_research\projects\rl_in_roboarm_research\03_papers").resolve()
    PDF_DIR: Path = Path(r"C:\Code\Smart-Manufacturing-Competition\Tang\HR_research\projects\rl_in_roboarm_research\03_papers\pdfs").resolve()
    META_CSV: Path = Path(r"C:\Code\Smart-Manufacturing-Competition\Tang\HR_research\projects\rl_in_roboarm_research\03_papers\metadata\ieee_metadata.csv").resolve()
    PARAMS_JSON: Path = Path(r"C:\Code\Smart-Manufacturing-Competition\Tang\HR_research\projects\rl_in_roboarm_research\03_papers\metadata\ieee_query_params.json").resolve()

    DOWNLOAD_PDFS: bool = True
    IEEE_HOME_URL: str = "https://ieeexplore.ieee.org/"
    IEEE_SEARCH_REFERER: str = "https://ieeexplore.ieee.org/search/searchresult.jsp"


cfg = Config()
