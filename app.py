#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import subprocess
import threading
import queue
import json
import os
from flask import Flask, render_template, Response, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # 允许跨域请求

# 全局变量用于管理进程和输出队列
current_process = None
output_queue = queue.Queue()

def execute_speedtest():
    """执行 speedtest 脚本并将输出放入队列"""
    global current_process
    
    # 首先尝试真实的 speedtest 路径，如果不存在则使用测试脚本
    script_path = "/usr/local/bin/speedtest"
    test_script_path = os.path.join(os.path.dirname(__file__), "test_speedtest.sh")
    
    if not os.path.exists(script_path):
        if os.path.exists(test_script_path):
            script_path = test_script_path
            output_queue.put("注意: 使用测试脚本 (真实 speedtest 不存在)\n")
        else:
            output_queue.put(f"错误: 脚本 {script_path} 不存在，测试脚本也不存在")
            return
    
    try:
        # 验证脚本路径和权限
        if not os.access(script_path, os.X_OK):
            output_queue.put(f"错误: 脚本 {script_path} 没有执行权限")
            return
        
        output_queue.put(f"开始执行 speedtest 测试...\n脚本路径: {script_path}\n")
        
        # 执行脚本
        current_process = subprocess.Popen(
            [script_path],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            universal_newlines=True,
            bufsize=1
        )
        
        # 实时读取输出
        for line in iter(current_process.stdout.readline, ''):
            if line:
                output_queue.put(line.rstrip('\n'))
        
        # 等待进程完成
        current_process.wait()
        if current_process.returncode == 0:
            output_queue.put("\n测试完成！")
        else:
            output_queue.put(f"\n脚本执行失败，退出码: {current_process.returncode}")
            
    except Exception as e:
        output_queue.put(f"执行错误: {str(e)}")
    finally:
        current_process = None
        output_queue.put(None)  # 结束标记

@app.route('/')
def index():
    """主页"""
    return render_template('index.html')

@app.route('/run_speedtest', methods=['POST'])
def run_speedtest():
    """启动 speedtest 测试"""
    global current_process
    
    if current_process and current_process.poll() is None:
        return jsonify({"error": "测试已在运行中"}), 400
    
    # 清空之前的输出
    while not output_queue.empty():
        try:
            output_queue.get_nowait()
        except queue.Empty:
            break
    
    # 在后台线程中执行脚本
    thread = threading.Thread(target=execute_speedtest)
    thread.daemon = True
    thread.start()
    
    return jsonify({"message": "测试已启动"})

@app.route('/stream')
def stream():
    """流式传输输出"""
    def generate():
        while True:
            try:
                # 等待输出，超时1秒
                output = output_queue.get(timeout=1)
                if output is None:  # 结束标记
                    break
                yield f"data: {json.dumps({'output': output})}\n\n"
            except queue.Empty:
                # 发送心跳保持连接
                yield f"data: {json.dumps({'output': ''})}\n\n"
    
    return Response(generate(), mimetype='text/plain')

@app.route('/stop_speedtest', methods=['POST'])
def stop_speedtest():
    """停止当前运行的 speedtest"""
    global current_process
    
    if current_process and current_process.poll() is None:
        try:
            current_process.terminate()
            # 等待进程结束
            current_process.wait(timeout=5)
            output_queue.put("\n测试已停止")
            return jsonify({"message": "测试已停止"})
        except subprocess.TimeoutExpired:
            current_process.kill()
            output_queue.put("\n测试已强制停止")
            return jsonify({"message": "测试已强制停止"})
    else:
        return jsonify({"error": "没有正在运行的测试"}), 400

@app.route('/status')
def status():
    """获取当前状态"""
    global current_process
    if current_process and current_process.poll() is None:
        return jsonify({"running": True})
    else:
        return jsonify({"running": False})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)