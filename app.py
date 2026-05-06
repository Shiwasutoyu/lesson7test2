import os
import io
import base64
from flask import Flask, request, render_template
import qrcode
from qrcode.constants import ERROR_CORRECT_L, ERROR_CORRECT_M, ERROR_CORRECT_Q, ERROR_CORRECT_H

app = Flask(__name__)

# 誤り訂正レベル対応
ERROR_MAP = {
    "L": ERROR_CORRECT_L,
    "M": ERROR_CORRECT_M,
    "Q": ERROR_CORRECT_Q,
    "H": ERROR_CORRECT_H,
}

@app.route("/", methods=["GET", "POST"])
def index():
    error = None
    img_data = None

    if request.method == "POST":
        try:
            text = request.form.get("text", "").strip()
            size = int(request.form.get("size", 300))
            border = int(request.form.get("border", 4))
            error_correction = request.form.get("error_correction", "M")

            # バリデーション
            if not text:
                raise ValueError("テキストを入力してください")
            if len(text) > 500:
                raise ValueError("テキストは500文字以内にしてください")
            if size <= 0 or size > 1024:
                raise ValueError("サイズは1〜1024の範囲で指定してください")
            if border < 0 or border > 20:
                raise ValueError("余白は0〜20の範囲で指定してください")

            # QRコード生成
            qr = qrcode.QRCode(
                version=None,
                error_correction=ERROR_MAP.get(error_correction, ERROR_CORRECT_M),
                box_size=10,
                border=border,
            )
            qr.add_data(text)
            qr.make(fit=True)

            img = qr.make_image(fill_color="black", back_color="white")

            # サイズ調整
            img = img.resize((size, size))

            # メモリ保存
            buf = io.BytesIO()
            img.save(buf, format="PNG")
            buf.seek(0)

            # Base64エンコード
            img_data = base64.b64encode(buf.read()).decode("utf-8")

        except Exception as e:
            error = f"エラー: {str(e)}"

    return render_template("index.html", img_data=img_data, error=error)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    debug = os.environ.get("DEBUG", "False").lower() == "true"
    app.run(host="0.0.0.0", port=port, debug=debug)