from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Config:
    # =========================
    # 1) 检索词配置
    # =========================
    TOPIC_TERMS: list = field(default_factory=lambda: [
        "USV",
        "unmanned surface vessel",
        "unmanned surface vehicle",
        "uncrewed surface vessel",
        "autonomous surface vessel",
        "surface vessel",
        "surface vehicle",
        "marine surface vehicle",
        "marine craft",
        "surface craft",
        "robotic surface vessel",
    ])

    CONTROL_TERMS: list = field(default_factory=lambda: [
        "course keeping",
        "heading control",
        "yaw control",
        "heading tracking",
        "trajectory tracking",
        "path following",
        "line-of-sight guidance",
        "LOS guidance",
        "station keeping",
        "dynamic positioning",
        "formation control",
        "cooperative control",
        "collision avoidance",
        "path planning",
    ])

    METHOD_TERMS: list = field(default_factory=lambda: [
        "Mamdani",
        "Takagi-Sugeno",
        "disturbance observer",
        "wave disturbance",
        "wind disturbance",
        "ocean current",
        "time delay",
        "communication delay",
        "sensor noise",
        "GPS error",
    ])

    # =========================
    # 2) 检索参数
    # =========================
    START_YEAR: int = 2023
    END_YEAR: int = 2026
    MAX_ITEMS: int = 40
    ROWS_PER_PAGE: int = 25
    SLEEP_S: float = 0.8

    SORT_BY: str = "citationCount"   # citationCount / downloadCount / publicationDate
    SORT_DESC: bool = True

    # ⚠️ 这个很重要：排序后只保留前100
    TOP_N_AFTER_SORT: int = 100

    # =========================
    # 3) 浏览器配置
    # =========================
    HEADLESS: bool = False

    # 不再使用固定 profile；改成临时 profile 的父目录
    TEMP_PROFILE_PARENT: Path = Path("./tmp_profiles").resolve()

    # =========================
    # 4) 输出目录配置
    # =========================
    BASE_DIR: Path = Path("./Paper_test").resolve()
    PDF_DIR: Path = Path("./Paper_test/pdfs").resolve()
    META_CSV: Path = Path("./Paper_test/ieee_top100_metadata.csv").resolve()
    PARAMS_JSON: Path = Path("./Paper_test/ieee_query_params.json").resolve()

    # =========================
    # 5) 执行开关
    # =========================
    DOWNLOAD_PDFS: bool = True

    # =========================
    # 6) 其他
    # =========================
    IEEE_HOME_URL: str = "https://ieeexplore.ieee.org/"
    IEEE_SEARCH_REFERER: str = "https://ieeexplore.ieee.org/search/searchresult.jsp"


cfg = Config()