from src.paper.pdf_reader import extract_pdf_text
from src.paper.experiment_locator import locate_experiment_text
from src.extractors.simulation_spec_extractor import extract_simulation_spec
from src.generators.code_generator import generate_code_project
from src.runners.sandbox_runner import run_generated_project
from src.runners.result_checker import check_run_result


def run_pipeline(pdf_path: str) -> dict:
    # 1. 读取 PDF / TXT 文本
    full_text = extract_pdf_text(pdf_path)

    # 2. 找到实验/仿真部分
    experiment_text = locate_experiment_text(full_text)

    # 3. 抽取结构化 spec
    spec, spec_path = extract_simulation_spec(experiment_text)

    # 4. 生成代码项目
    project_dir = generate_code_project(spec)

    # 5. 自动运行生成项目
    run_result = run_generated_project(project_dir)

    # 6. 检查运行结果
    check_result = check_run_result(project_dir, run_result)

    return {
        "spec": spec,
        "spec_path": spec_path,
        "project_dir": project_dir,
        "run_status": "success" if run_result.get("success") else "failed",
        "run_result": run_result,
        "check_result": check_result,
    }
