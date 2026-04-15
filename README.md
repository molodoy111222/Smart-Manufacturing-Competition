"# Smart-Manufacturing-Competition" 

上传操作:
git status
git add .
git commit -m "remove python files and add team folders"
git push origin main

每次开发前记得拉取仓库:
git pull --rebase origin main

激活conda:
第一次使用:
conda env create -f environment.yml
后续使用其他人更新好的.yml:
conda env update -f environment.yml --prune
conda activate env

如果终端不能连接到github，以管理员模式启动cmd，尝试:（7890替换为自己的代理端口）
set https_proxy=http://127.0.0.1:7890
set http_proxy=http://127.0.0.1:7890
curl -I https://github.com

git config --global http.proxy  http://127.0.0.1:7897
git config --global https.proxy http://127.0.0.1:7897

批量清理迁移过去的原始知识库
cd /Users/joe/Downloads/codex/Smart-Manufacturing-Competition/Yu/Analysis && for d in data/chunks data/cleaned data/example data/raw; do find "$d" -mindepth 1 -exec rm -rf {} +; done
清理pdf和mineru输出内容
find "/Users/joe/Downloads/codex/Smart-Manufacturing-Competition/Yu/DownloadPDF/Paper_test/mineru_out" -mindepth 1 -exec rm -rf {} + && \
find "/Users/joe/Downloads/codex/Smart-Manufacturing-Competition/Yu/DownloadPDF/Paper_test/pdfs" -mindepth 1 -exec rm -rf {} +


执行脚本顺序
cd /Users/joe/Downloads/codex/Smart-Manufacturing-Competition/Yu/DownloadPDF && \
source /opt/anaconda3/etc/profile.d/conda.sh && \
conda activate env && \
python ieee_pipeline.py && \
python mineru_convert.py && \
cd ../Analysis && \
python -m src.main && \
python -m src.polish_standard_paper