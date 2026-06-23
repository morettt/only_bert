import os
from modelscope import snapshot_download

os.makedirs('./bert-model', exist_ok=True)

snapshot_download(
    model_id='morelle/Omni_fn_bert',
    local_dir='./bert-model'
)

print("下载完成！")