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

