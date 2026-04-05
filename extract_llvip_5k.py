import os
import shutil

# ====================== 你的路径（完全对应你的环境）======================
source_visible = r"E:\Google\LLVIP\LLVIP\visible\train"
source_infrared = r"E:\Google\LLVIP\LLVIP\infrared\train"
target_root = r"D:\pythonProject\pythonProjethongwai\pytorch-CycleGAN-and-pix2pix\datasets\llvip_ir"
max_count = 5000  # 提取前5000对
# ==========================================================================

# 1. 创建目标文件夹
trainA_path = os.path.join(target_root, "trainA")
trainB_path = os.path.join(target_root, "trainB")
os.makedirs(trainA_path, exist_ok=True)
os.makedirs(trainB_path, exist_ok=True)

# 2. 获取所有可见光图片，按文件名排序
visible_files = sorted([f for f in os.listdir(source_visible) if f.lower().endswith((".jpg", ".png"))])

# 3. 复制前5000对
count = 0
for filename in visible_files:
    if count >= max_count:
        break
    # 可见光路径
    src_vis = os.path.join(source_visible, filename)
    dst_vis = os.path.join(trainA_path, filename)
    # 红外路径（文件名完全对应）
    src_ir = os.path.join(source_infrared, filename)
    dst_ir = os.path.join(trainB_path, filename)

    # 复制文件
    if os.path.exists(src_ir):
        shutil.copy2(src_vis, dst_vis)
        shutil.copy2(src_ir, dst_ir)
        count += 1
        print(f"已复制 {count}/{max_count}: {filename}")

print("\n" + "=" * 50)
print(f"✅ 提取完成！共成功复制 {count} 对图像")
print(f"📂 目标目录：{target_root}")
print("=" * 50)