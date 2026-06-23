
## 流程


```bash
conda create -n only-bert python=3.10 -y
conda activate only-bert

# 安装依赖、下载模型
pip install -r requirements.txt
python dow.py

# 启动api服务
python omni_bert_api.py

# 测试
python test_latency.py
```
