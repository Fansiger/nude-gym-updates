# Nude 更新分发

这里只存放 Nude Android 的安装包与更新清单，不存放源码。

## 下载安装包

最新版 **1.2.50**：

- 手机（arm64，绝大多数安卓机）：[Nude-1.2.50-arm64-v8a.apk](https://github.com/Fansiger/nude-gym-updates/releases/download/v1.2.50/Nude-1.2.50-arm64-v8a.apk)
- 模拟器 / Intel 设备：暂不提供

全部历史版本见 [Releases](https://github.com/Fansiger/nude-gym-updates/releases)。装好后在 App 里的「我的 → 检查更新」可以后续自动收到新版本。

## 更新清单

App 内读取的清单地址（双源，取 versionCode 更大的那份）：

- `https://fastly.jsdelivr.net/gh/Fansiger/nude-gym-updates@main/update.json`
- `https://ghproxy.net/https://raw.githubusercontent.com/Fansiger/nude-gym-updates/main/update.json`

## 发版流程

修改 `release-request.json` 并提交到 `main`，GitHub Actions 会自动：

1. 按 `assets.<abi>.url` 或 `assets.<abi>.parts[]` 顺序拉取分片并拼接；
2. 校验 `sha256` 与大小；
3. 创建/更新 `v<version>` Release，上传 `Nude-<version>-<abi>.apk`；
4. 用实际文件重算校验值并回写 `update.json`。

`parts` 用于绕开单次上传限制：安装包先切块上传到中转空间，Actions 拼回完整包后再入 Release，用户拿到的是完整单个 APK。

## 约定

- `update.json` 的 `versionCode` 必须大于当前线上版本。
- APK 文件名固定为 `Nude-<version>-<abi>.apk`。
- 清单里的 `sha256` 必须与实际上传的 APK 一致。
- Release tag 使用 `v<version>`，例如 `v1.2.50`。
