"""
ComfyUI 图文机生图脚本 (v2 旧版方案)
基于「自动生图」技能已验证的工作模式：
- 硬编码 workflow JSON（不读文件、不转换格式）
- history/{prompt_id} 精确轮询（不扫全量 history）
- 超时即报错，不卡死
用法: python comfyui_gen.py --prompt "提示词" --output "输出路径.png" [--width 1242] [--height 900]
"""
import argparse
import json
import os
import random
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

COMFYUI_URL = "http://127.0.0.1:8188"
TIMEOUT = 300  # 单张最长等 5 分钟


def build_prompt(prompt_text, width, height, filename_prefix):
    """硬编码 ComfyUI API prompt JSON，按旧版「自动生图」模式"""
    return {
        "91": {
            "class_type": "UNETLoader",
            "inputs": {
                "unet_name": "z_image_turbo_bf16.safetensors",
                "weight_dtype": "default"
            }
        },
        "89": {
            "class_type": "ModelSamplingAuraFlow",
            "inputs": {
                "model": ["91", 0],
                "shift": 2.0
            }
        },
        "92": {
            "class_type": "CLIPLoader",
            "inputs": {
                "clip_name": "qwen_3_4b.safetensors",
                "type": "lumina2"
            }
        },
        "93": {
            "class_type": "VAELoader",
            "inputs": {
                "vae_name": "ae.safetensors"
            }
        },
        "112": {
            "class_type": "CLIPTextEncode",
            "inputs": {
                "clip": ["92", 0],
                "text": prompt_text
            }
        },
        "100": {
            "class_type": "ConditioningZeroOut",
            "inputs": {
                "conditioning": ["112", 0]
            }
        },
        "94": {
            "class_type": "EmptySD3LatentImage",
            "inputs": {
                "width": width,
                "height": height,
                "batch_size": 1
            }
        },
        "97": {
            "class_type": "KSampler",
            "inputs": {
                "model": ["89", 0],
                "positive": ["112", 0],
                "negative": ["100", 0],
                "latent_image": ["94", 0],
                "seed": random.randint(1, 999999999999999),
                "control_after_generate": "randomize",
                "steps": 8,
                "cfg": 1.0,
                "sampler_name": "euler",
                "scheduler": "simple",
                "denoise": 1.0
            }
        },
        "95": {
            "class_type": "VAEDecode",
            "inputs": {
                "samples": ["97", 0],
                "vae": ["93", 0]
            }
        },
        "87": {
            "class_type": "SaveImage",
            "inputs": {
                "images": ["95", 0],
                "filename_prefix": filename_prefix
            }
        }
    }


def queue_prompt(workflow):
    """提交任务到 ComfyUI，返回 prompt_id"""
    data = json.dumps({"prompt": workflow}).encode("utf-8")
    req = urllib.request.Request(
        f"{COMFYUI_URL}/prompt",
        data=data,
        headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=10) as resp:
        result = json.loads(resp.read())
    pid = result.get("prompt_id")
    if not pid:
        raise RuntimeError(f"ComfyUI 返回异常: {result}")
    return pid


def wait_for_result(prompt_id, timeout=TIMEOUT):
    """轮询 history/{prompt_id} 直到生成完成，返回 outputs dict"""
    url = f"{COMFYUI_URL}/history/{prompt_id}"
    start = time.time()

    while time.time() - start < timeout:
        try:
            req = urllib.request.Request(url)
            with urllib.request.urlopen(req, timeout=10) as resp:
                history = json.loads(resp.read())
        except Exception:
            time.sleep(3)
            print(".", end="", flush=True)
            continue

        if prompt_id in history:
            entry = history[prompt_id]
            outputs = entry.get("outputs", {})
            if outputs:
                print(" 完成！")
                return outputs
            # 有记录但没 outputs → 可能还在跑
        time.sleep(3)
        print(".", end="", flush=True)

    raise TimeoutError(
        f"等待超时（{timeout}s）\n"
        f"请检查: ① ComfyUI 是否运行 ② 浏览器打开 {COMFYUI_URL} 查看队列 ③ prompt_id={prompt_id}"
    )


def get_output_image(outputs):
    """从 outputs dict 中提取第一张图片的信息"""
    for node_id, node_out in outputs.items():
        for img in node_out.get("images", []):
            return img
    raise RuntimeError(f"outputs 中未找到图片: {outputs}")


def download_image(image_info, output_path):
    """从 ComfyUI /view 下载图片到指定路径"""
    filename = image_info["filename"]
    subfolder = image_info.get("subfolder", "")
    img_type = image_info.get("type", "output")

    params = urllib.parse.urlencode({
        "filename": filename,
        "subfolder": subfolder,
        "type": img_type
    })
    url = f"{COMFYUI_URL}/view?{params}"

    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    try:
        with urllib.request.urlopen(url, timeout=30) as resp:
            with open(output_path, "wb") as f:
                f.write(resp.read())
    except Exception as e:
        raise RuntimeError(f"下载图片失败: {url}\n错误: {e}")


def generate(prompt_text, output_path, width=1242, height=900):
    """主函数：生成一张图并保存到 output_path"""
    print(f"提示词: {prompt_text[:80]}...")
    print(f"尺寸: {width}×{height}")
    print(f"输出: {output_path}")

    # ComfyUI 文件名前缀用英文避免编码问题
    import re
    basename = os.path.splitext(os.path.basename(output_path))[0]
    card_match = re.search(r'(card_\d+)', basename)
    safe_prefix = card_match.group(1) if card_match else f"img_{abs(hash(basename)) % 10000:04d}"

    prompt = build_prompt(prompt_text, width, height, safe_prefix)

    print("提交任务...", end="", flush=True)
    prompt_id = queue_prompt(prompt)
    print(f" ID={prompt_id}")

    print("等待生成", end="", flush=True)
    outputs = wait_for_result(prompt_id)

    image_info = get_output_image(outputs)
    print(f"图片: {image_info['filename']}")

    download_image(image_info, output_path)
    sz_kb = os.path.getsize(output_path) / 1024
    print(f"已保存: {output_path} ({sz_kb:.0f} KB)")
    return True


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="ComfyUI 图文机生图 (v2)")
    parser.add_argument("--prompt", required=True, help="正向提示词")
    parser.add_argument("--output", required=True, help="输出图片路径（含文件名）")
    parser.add_argument("--width", type=int, default=1242)
    parser.add_argument("--height", type=int, default=900)
    args = parser.parse_args()

    success = generate(args.prompt, args.output, args.width, args.height)
    sys.exit(0 if success else 1)
