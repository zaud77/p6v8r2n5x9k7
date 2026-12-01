# 6.18.21 AOSP GKI

Android 17 · KMI 5 · ARM64 · 4 KiB

在 **Actions → 6.18.21 AOSP GKI → Run workflow** 中填写目标设备序列号，按需选择构建选项。此配置面向 PYB110，默认保留该机型的内核后缀和构建时间。

所有任务使用 AOSP 工具链直接构建 GKI Image，并自动复用编译缓存。通过镜像与原厂模块接口校验后，任务生成与目标序列号绑定的 AnyKernel3 刷写包，并通过私有渠道交付。启用 NoMount 时，任务同时生成配套模块。
