# lesson7test1
# QRコード生成ツール（Flask + Render対応）

フォームに入力したテキストからQRコード（PNG）を生成し、その場で表示＆ダウンロードできます。

---

## ローカル実行

```bash
python -m venv env
source env/bin/activate  # Windows: env\Scripts\activate

pip install -r requirements.txt
python app.py