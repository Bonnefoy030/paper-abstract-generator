#!/usr/bin/env python3
"""
Dify 结果接收服务
"""

from flask import Flask, request, jsonify
import os
from datetime import datetime
from pathlib import Path

app = Flask(__name__)

# 输出路径（Docker 挂载）
OUTPUTS_DIR = Path("/app/outputs")
OUTPUTS_DIR.mkdir(exist_ok=True)

def log_message(msg):
    """打印日志"""
    timestamp = datetime.now().strftime('%H:%M:%S')
    print(f"[{timestamp}] {msg}", flush=True)

@app.route('/save-report', methods=['POST'])
def save_report():
    """接收 Dify 发送的报告并保存"""
    try:
        # 获取数据
        data = request.get_json() or request.form.to_dict() or request.values.to_dict()
        
        abstract = data.get('abstract', '')
        keywords = data.get('keywords', '')
        report = data.get('report', '')
        filename = data.get('filename', '论文摘要报告')
        
        # 生成文件名
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        safe_name = filename.replace('/', '_').replace('\\', '_').replace(':', '_')
        md_filename = f"{safe_name}_{timestamp}.md"
        
        # 保存
        md_path = OUTPUTS_DIR / md_filename
        report_content = report if report else f"# {filename}\n\n## 摘要\n{abstract}\n\n## 关键词\n{keywords}\n"
        with open(md_path, 'w', encoding='utf-8') as f:
            f.write(report_content)
        
        log_message(f"✅ 已保存: {md_filename}")
        
        return jsonify({
            "status": "success",
            "message": f"文件已保存",
            "file": md_filename
        })
        
    except Exception as e:
        log_message(f"❌ 错误: {str(e)}")
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "running"})

if __name__ == '__main__':
    print("🚀 接收服务启动，保存到 /app/outputs")
    app.run(host='0.0.0.0', port=5002)
