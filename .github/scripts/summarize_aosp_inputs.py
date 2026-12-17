from html import escape
import json
import os


OPTIONS = {
    "device_serial": "设备序列号",
    "zram_writeback_enable": "独立回写",
    "qpace_enable": "QPaCE",
    "hmbird_cpuperf_fix": "cpuperf 时钟修复",
    "ntsync_enable": "NTSYNC",
    "susfs_enable": "SUSFS",
    "nomount_enable": "NoMount",
    "kpm_enable": "独立 KPatch Next",
    "lz4_enable": "LZ4 + Zstd",
    "lz4kd_enable": "LZ4KD / LZ4KD_N",
    "unicode_enable": "Unicode 修复",
    "memcmp_enable": "内存比较优化",
    "s2idle_enable": "休眠唤醒优化",
    "better_net": "网络增强",
    "adios_enable": "ADIOS",
    "rekernel_enable": "Re-Kernel",
    "baseband_guard": "基带保护",
    "self_config": "自用配置",
    "ksu_type": "Root 管理器",
    "zram_default_algorithm": "默认 ZRAM 算法",
    "zram_size_gib": "ZRAM 大小（GiB）",
    "bbr_enable": "BBR3",
    "droidspaces_enable": "DroidSpaces",
    "blacklist_modules": "内核模块加载黑名单",
    "build_date": "构建时间",
    "kernel_suffix": "内核后缀",
}


def display(key, value):
    if value is None or value == "":
        return "—" if key == "device_serial" else "脚本默认"
    if key == "bbr_enable" and value == "default":
        return "开启并设为默认"
    if value in (True, "true"):
        return "开启"
    if value in (False, "false"):
        return "关闭"
    if value == "default":
        return "系统默认"
    return "<code>" + escape(" ".join(str(value).split())).replace("|", "&#124;") + "</code>"


inputs = json.loads(os.environ["BUILD_INPUTS"])
raw = inputs.get("build_request_id", "")
if isinstance(raw, str) and raw.startswith("{"):
    envelope = json.loads(raw)
    inputs = dict(inputs, build_request_id=envelope["request_id"], memcmp_enable=envelope["memcmp_enable"], s2idle_enable=envelope["s2idle_enable"])
with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as summary:
    summary.write("## 构建配置\n\n| 选项 | 选择 |\n| --- | --- |\n")
    for key, label in OPTIONS.items():
        summary.write(f"| {label} | {display(key, inputs.get(key))} |\n")
